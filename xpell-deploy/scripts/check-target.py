#!/usr/bin/env python3
"""Compare an approved manifest to an independently measured deployment plan."""
import argparse
import hashlib
import json
from pathlib import Path
import re


ENVIRONMENTS = ("stage", "production")
ACTIONS = ("deploy", "backup", "restore", "rollback")


def unique_fields(pairs):
    fields = dict(pairs)
    if len(fields) != len(pairs):
        raise ValueError("duplicate field")
    return fields


def read_object(file):
    raw = Path(file).read_bytes()
    return json.loads(raw, object_pairs_hook=unique_fields), hashlib.sha256(raw).hexdigest()


def require(condition, error):
    if not condition:
        raise ValueError(error)


def fields(value, expected):
    return isinstance(value, dict) and set(value) == set(expected.split())


def matches(value, pattern):
    return isinstance(value, str) and re.fullmatch(pattern, value) is not None


def identity(value):
    return matches(value, r"[A-Za-z0-9][A-Za-z0-9._:/-]{0,159}")


def sha256(value):
    return matches(value, r"[0-9a-f]{64}")


def validate_manifest(m):
    require(fields(m, "schema environment application instance workload ingress store binding_sha256 artifact dispatch"),
            "invalid manifest fields")
    require(type(m["schema"]) is int and m["schema"] == 1 and m["environment"] in ENVIRONMENTS,
            "invalid manifest version or environment")
    require(all(identity(m[key]) for key in ("application", "instance", "workload", "ingress", "store")),
            "invalid target identity")
    require(sha256(m["binding_sha256"]), "invalid configuration binding")
    require(m["dispatch"] in ("disabled", "configured"), "invalid dispatch setting")
    require(m["environment"] != "stage" or m["dispatch"] == "disabled", "Stage dispatch must be disabled")
    a = m["artifact"]
    require(fields(a, "commit lock_sha256 image_digest image_config_digest platform"), "invalid artifact fields")
    require(matches(a["commit"], r"[0-9a-f]{40}") and sha256(a["lock_sha256"]) and
            all(matches(a[key], r"sha256:[0-9a-f]{64}") for key in ("image_digest", "image_config_digest")) and
            matches(a["platform"], r"linux/(arm64|amd64)"), "invalid artifact provenance")


def check(environment, action, manifest_file, observed_file, scope_file, restore_store):
    require(environment in ENVIRONMENTS and action in ACTIONS, "explicit environment and action required")
    manifest, digest = read_object(manifest_file)
    observed, _ = read_object(observed_file)
    scope, _ = read_object(scope_file)
    validate_manifest(manifest)
    validate_manifest(observed)
    require(manifest["environment"] == environment and observed == manifest, "target or effective plan mismatch")
    require(fields(scope, "environment manifest_sha256 action approval production_authorized restore_store"),
            "missing or invalid action scope")
    require(scope["environment"] == environment and scope["manifest_sha256"] == digest and
            scope["action"] == action and identity(scope["approval"]), "approval scope mismatch")
    require(scope["production_authorized"] is (environment == "production"),
            "separate Production approval required")
    if action == "restore":
        require(identity(restore_store) and restore_store == scope["restore_store"] and
                restore_store != manifest["store"], "restore requires its own approved isolated store")
    else:
        require(restore_store is None and scope["restore_store"] is None, "unexpected restore target")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--environment", choices=ENVIRONMENTS, required=True)
    parser.add_argument("--action", choices=ACTIONS, required=True)
    parser.add_argument("--manifest", required=True)
    parser.add_argument("--observed", required=True)
    parser.add_argument("--scope", required=True)
    parser.add_argument("--restore-store")
    args = parser.parse_args()
    try:
        check(args.environment, args.action, args.manifest, args.observed, args.scope, args.restore_store)
    except (ValueError, OSError):
        parser.exit(1, "Target check rejected. Verify manifest, live identity and action scope.\n")
    print("Target, effective plan and recorded action scope match.")


if __name__ == "__main__":
    main()
