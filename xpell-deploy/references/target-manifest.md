# Target manifest v1

Select `stage` or `production` explicitly for every release operation. Resolve
the manifest from the owning application's approved environment inventory.
Collect a fresh observed manifest from the exact host, effective create plan,
and store identity. For a first deployment, compare the planned identity to
the reviewed target and record the required absence and isolation checks.
Collect the existing workload and predecessor evidence separately for upgrades.
Before mutation and at stopped-create readback, repeat the comparison against
the actual host and applicable plan. Avoid printing resolved secrets.

The two manifests use the same format. Identifiers are opaque, stable values
from the respective deployment contract. `ingress` identifies the effective
binding and access boundary. `store` identifies the environment-owned durable
data target. `binding_sha256` hashes the application's reviewed, canonical
non-secret configuration manifest, including effective storage references,
network, credential references, launch switches, resource bounds and policy. For browser-accessible Stage,
bind the exact HTTPS origin, edge authentication policy and audience, private
transport and fallback identity. See [the browser access contract](stage-browser-access.md).
The owning application specifies normalization and how to verify resolved
identities. Hashes bind provenance and are insufficient for isolation evidence.

```json
{
  "schema": 1,
  "environment": "stage",
  "application": "example",
  "instance": "example-host",
  "workload": "example-stage",
  "ingress": "example-private-stage",
  "store": "example-stage-store",
  "binding_sha256": "aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa",
  "artifact": {
    "commit": "bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb",
    "lock_sha256": "cccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccc",
    "image_digest": "sha256:dddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddd",
    "image_config_digest": "sha256:eeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeee",
    "platform": "linux/amd64"
  },
  "dispatch": "disabled"
}
```

From a separate authenticated approval record, create a local scope object
with these exact fields. Keep the authoritative approval and scope private.

| Field | Value |
| --- | --- |
| `environment` | Explicit `stage` or `production` |
| `manifest_sha256` | SHA-256 of the approved manifest file bytes |
| `action` | Exactly one of `deploy`, `backup`, `restore`, `rollback` |
| `approval` | Stable identifier of the verified approval record |
| `production_authorized` | True only with separate explicit Production approval |
| `restore_store` | For restore, exact isolated destination identity. Otherwise null. |

```sh
python3 scripts/check-target.py --environment stage --action deploy \
  --manifest approved.json --observed observed.json --scope scope.json
```

Run with the actual action before deployment or protected data access. Pass
`--restore-store` for restore. Resolve both backup source and isolated target
from approved inventory, and verify target ownership, permissions, backend,
emptiness or expected generation and cross-environment denial separately.
Use the application's native mechanism. An initial deployment can rehearse
backup and restore using a synthetic fixture isolated from the live target.

The helper only compares local records. Authenticate and refresh approvals
and measure actual identities independently. If the records are absent, stale
or contradictory, stop before mutation. Keep the owning application checks
for artifact admission, readiness, data custody, durable effects and rollback.
