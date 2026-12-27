import copy
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


CHECKER = Path(__file__).with_name("check-release-source.py")
PIN = {
    "repository": "https://git.example.test/project/application",
    "visibility": "private",
    "ref": "refs/heads/reviewed",
    "commit": "a" * 40,
    "tree": "b" * 40,
}


class ReleaseSourceTests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name)
        dependency = {**PIN, "repository": "https://git.example.test/project/dependency"}
        self.plan = {"schema": 1, "sources": {"application": PIN.copy(), "dependency": dependency},
                     "locks": {"package-lock.json": "c" * 64}, "inputs_sha256": "d" * 64}
        self.observed = copy.deepcopy(self.plan)
        del self.observed["schema"]
        for pin in self.observed["sources"].values():
            pin.update(ref_commit=pin["commit"], authenticated=True,
                       ref_fetch_verified=True, checkout_clean=True)

    def file(self, name, value):
        path = self.root / name
        path.write_text(json.dumps(value), encoding="utf-8")
        return path

    def run_check(self, *, deploy=False, bad_receipt=False, bad_artifact=False):
        manifest = self.file("plan.json", self.plan)
        observed = self.file("observed.json", self.observed)
        args = [sys.executable, str(CHECKER), "--manifest", str(manifest), "--observed", str(observed),
                "--phase", "pre-deploy" if deploy else "pre-build"]
        if deploy:
            digest = hashlib.sha256(manifest.read_bytes()).hexdigest()
            receipt = self.file("receipt.json", {"source_manifest_sha256": "0" * 64 if bad_receipt else digest,
                                                 "artifacts": {"oci-manifest": "e" * 64}})
            artifacts = self.file("artifacts.json", {"oci-manifest": ("f" if bad_artifact else "e") * 64})
            args.extend(["--receipt", str(receipt), "--artifacts", str(artifacts)])
        return subprocess.run(args, capture_output=True, text=True)

    def test_reviewed_branch_passes_both_phases(self):
        for deploy in (False, True):
            with self.subTest(deploy=deploy):
                self.assertEqual(self.run_check(deploy=deploy).returncode, 0)

    def test_missing_source_blocks(self):
        del self.observed["sources"]["dependency"]
        self.assertNotEqual(self.run_check().returncode, 0)

    def test_unreachable_or_unverified_commit_blocks(self):
        source = self.observed["sources"]["application"]
        for key in ("authenticated", "ref_fetch_verified", "checkout_clean"):
            with self.subTest(key=key):
                source[key] = False
                self.assertNotEqual(self.run_check().returncode, 0)
                source[key] = True

    def test_wrong_ref_tree_or_visibility_blocks(self):
        source = self.observed["sources"]["application"]
        for key, value in {"ref": "refs/heads/other", "ref_commit": "c" * 40, "tree": "d" * 40,
                           "commit": "e" * 40, "visibility": "public"}.items():
            with self.subTest(key=key):
                previous = source[key]
                source[key] = value
                self.assertNotEqual(self.run_check().returncode, 0)
                source[key] = previous

    def test_lock_or_input_mismatch_blocks(self):
        for key, value in {"locks": {"package-lock.json": "f" * 64}, "inputs_sha256": "f" * 64}.items():
            with self.subTest(key=key):
                previous = self.observed[key]
                self.observed[key] = value
                self.assertNotEqual(self.run_check().returncode, 0)
                self.observed[key] = previous

    def test_release_receipt_and_artifact_must_match(self):
        for key in ("bad_receipt", "bad_artifact"):
            with self.subTest(key=key):
                self.assertNotEqual(self.run_check(deploy=True, **{key: True}).returncode, 0)


if __name__ == "__main__":
    unittest.main()
