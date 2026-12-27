#!/usr/bin/env python3
"""Check approved release sources against observed Git and artifact evidence."""
import argparse
import hashlib
import json
from pathlib import Path
import re


def require(condition, message):
    if not condition:
        raise ValueError(message)


def unique_fields(pairs):
    result = dict(pairs)
    require(len(result) == len(pairs), "duplicate field")
    return result


def read_object(path):
    raw = Path(path).read_bytes()
    return json.loads(raw, object_pairs_hook=unique_fields), hashlib.sha256(raw).hexdigest()


def fields(value, names):
    return isinstance(value, dict) and set(value) == set(names.split())


def matches(value, pattern):
    return isinstance(value, str) and re.fullmatch(pattern, value) is not None


def object_id(value):
    return matches(value, r"(?:[0-9a-f]{40}|[0-9a-f]{64})") and any(c != "0" for c in value)


def valid_ref(value):
    return (matches(value, r"refs/(?:heads|tags)/[A-Za-z0-9._/-]+")
            and ".." not in value and "//" not in value
            and not value.endswith(("/", "."))
            and all(not part.startswith(".") and not part.endswith(".lock")
                    for part in value.split("/")))


def digest_map(value):
    return isinstance(value, dict) and bool(value) and all(
        matches(key, r"[A-Za-z0-9][A-Za-z0-9._/-]*")
        and matches(digest, r"[0-9a-f]{64}") for key, digest in value.items()
    )


def validate_source(source):
    require(fields(source, "repository visibility ref commit tree"), "invalid source pin")
    require(matches(source["repository"], r"https://[A-Za-z0-9.-]+(?::[0-9]+)?(?:/[A-Za-z0-9_.-]+){2,}")
            and all(part not in (".", "..") for part in source["repository"].split("/")[3:]),
            "invalid repository identity")
    require(source["visibility"] in ("public", "private", "internal"), "invalid approved visibility")
    require(valid_ref(source["ref"]), "invalid approved remote ref")
    require(object_id(source["commit"]) and object_id(source["tree"])
            and len(source["commit"]) == len(source["tree"]), "invalid commit or tree")


def check(phase, manifest_file, observed_file, receipt_file=None, artifact_file=None):
    manifest, manifest_digest = read_object(manifest_file)
    observed, _ = read_object(observed_file)
    require(fields(manifest, "schema sources locks inputs_sha256") and type(manifest["schema"]) is int
            and manifest["schema"] == 1, "invalid release source manifest")
    sources = manifest["sources"]
    require(isinstance(sources, dict) and "application" in sources, "application source pin required")
    require(digest_map(manifest["locks"]), "missing or invalid dependency locks")
    require(matches(manifest["inputs_sha256"], r"[0-9a-f]{64}"), "invalid build input digest")
    require(fields(observed, "sources locks inputs_sha256")
            and isinstance(observed["sources"], dict) and set(observed["sources"]) == set(sources),
            "remote source inventory mismatch")
    for name, pin in sources.items():
        validate_source(pin)
        actual = observed["sources"][name]
        require(fields(actual, "repository visibility ref ref_commit commit tree "
                               "authenticated ref_fetch_verified checkout_clean"), "missing remote readback")
        require(actual["authenticated"] is True and actual["ref_fetch_verified"] is True,
                "authenticated ref retrieval not verified")
        require(actual["checkout_clean"] is True, "uncommitted build source")
        require(all(actual[key] == pin[key] for key in pin), "remote repository, visibility, ref, commit or tree mismatch")
        require(actual["ref_commit"] == pin["commit"], "approved ref does not resolve to the pinned commit")
    require(observed["locks"] == manifest["locks"] and observed["inputs_sha256"] == manifest["inputs_sha256"],
            "dependency lock or build input mismatch")
    if phase == "pre-build":
        require(receipt_file is None and artifact_file is None, "unexpected artifact evidence for pre-build")
    elif phase == "pre-deploy":
        require(receipt_file is not None and artifact_file is not None, "release receipt and artifact readback required")
        receipt, _ = read_object(receipt_file)
        artifacts, _ = read_object(artifact_file)
        require(fields(receipt, "source_manifest_sha256 artifacts")
                and receipt["source_manifest_sha256"] == manifest_digest, "release receipt source mismatch")
        require(digest_map(receipt["artifacts"]) and artifacts == receipt["artifacts"], "artifact digest mismatch")
    else:
        raise ValueError("unknown verification phase")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--phase", choices=("pre-build", "pre-deploy"), required=True)
    parser.add_argument("--manifest", required=True)
    parser.add_argument("--observed", required=True)
    parser.add_argument("--receipt")
    parser.add_argument("--artifacts")
    args = parser.parse_args()
    try:
        check(args.phase, args.manifest, args.observed, args.receipt, args.artifacts)
    except ValueError as error:
        parser.exit(1, f"NO-GO: {error}\n")
    except OSError:
        parser.exit(1, "NO-GO: required evidence file could not be read\n")
    print("PASS: release source evidence matches")


if __name__ == "__main__":
    main()
