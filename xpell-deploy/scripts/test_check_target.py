import copy
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


CHECK = Path(__file__).with_name("check-target.py")


class TargetCheck(unittest.TestCase):
    def setUp(self):
        root = tempfile.TemporaryDirectory()
        self.addCleanup(root.cleanup)
        self.root = Path(root.name)
        self.stage = {
            "schema": 1, "environment": "stage", "application": "example",
            "instance": "example-host", "workload": "example-stage",
            "ingress": "example-stage-private", "store": "example-stage-db",
            "binding_sha256": "a" * 64, "dispatch": "disabled",
            "artifact": {
                "commit": "a" * 40, "lock_sha256": "b" * 64,
                "image_digest": "sha256:" + "c" * 64, "image_config_digest": "sha256:" + "d" * 64,
                "platform": "linux/amd64",
            },
        }
        self.production = dict(self.stage, environment="production", workload="example-prod",
                               ingress="example-prod-ingress", store="example-prod-db", dispatch="configured")

    def run_check(self, manifest, environment="stage", action="deploy", observed=None,
                  scope_changes=None, restore=None, omit=()):
        def write(name, value):
            payload = json.dumps(value).encode()
            (self.root / name).write_bytes(payload)
            return hashlib.sha256(payload).hexdigest()

        digest = write("manifest", manifest)
        write("observed", observed if observed is not None else manifest)
        scope = dict(environment=environment, manifest_sha256=digest, action=action,
                     approval="synthetic-approval", production_authorized=environment == "production",
                     restore_store=restore)
        scope.update(scope_changes or {})
        write("scope", scope)
        flags = {"environment": environment, "action": action,
                 **{key: str(self.root / key) for key in ("manifest", "observed", "scope")}}
        if restore is not None:
            flags["restore-store"] = restore
        args = [item for key, value in flags.items() if key not in omit
                for item in ("--" + key, value)]
        return subprocess.run([sys.executable, str(CHECK), *args], capture_output=True, check=False).returncode

    def test_both_environments_and_repeat(self):
        self.assertEqual(self.run_check(self.stage), 0)
        self.assertEqual(self.run_check(self.stage), 0)
        self.assertEqual(self.run_check(self.production, "production"), 0)

    def test_environment_and_scope_required(self):
        for flag in ("environment", "action", "scope"):
            with self.subTest(flag=flag):
                self.assertNotEqual(self.run_check(self.stage, omit=(flag,)), 0)
        self.assertNotEqual(self.run_check(self.stage, "production"), 0)
        self.assertNotEqual(self.run_check(self.production, "production",
                                          scope_changes={"production_authorized": False}), 0)
        self.assertNotEqual(self.run_check(self.stage, scope_changes={"manifest_sha256": "e" * 64}), 0)

    def test_actual_target_and_artifact(self):
        for field in ("instance", "workload", "store", "binding_sha256", "ingress", "artifact"):
            live = copy.deepcopy(self.stage)
            live[field] = {"binding_sha256": "e" * 64,
                           "artifact": dict(self.stage["artifact"], commit="b" * 40)}.get(field, "wrong")
            with self.subTest(field=field):
                self.assertNotEqual(self.run_check(self.stage, observed=live), 0)

    def test_data_actions(self):
        self.assertEqual(self.run_check(self.stage, action="backup"), 0)
        self.assertEqual(self.run_check(self.stage, action="rollback"), 0)
        self.assertNotEqual(self.run_check(self.stage, action="backup", scope_changes={"action": "deploy"}), 0)
        self.assertNotEqual(self.run_check(self.stage, action="rollback",
                                          scope_changes={"environment": "production"}), 0)
        self.assertEqual(self.run_check(self.stage, action="restore", restore="stage-restore"), 0)
        self.assertNotEqual(self.run_check(self.stage, action="restore", restore=self.stage["store"]), 0)
        self.assertNotEqual(self.run_check(self.stage, action="restore", restore=self.production["store"],
                                          scope_changes={"restore_store": "stage-restore"}), 0)
        self.assertNotEqual(self.run_check(self.stage, action="restore"), 0)

    def test_stage_dispatch_remains_disabled(self):
        self.assertNotEqual(self.run_check(dict(self.stage, dispatch="configured")), 0)


if __name__ == "__main__":
    unittest.main()
