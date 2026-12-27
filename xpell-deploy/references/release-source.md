# Remote source verification v1

Perform this check before building for Stage or Production and again before
deployment. A locally sealed image does not establish remote source custody.

1. Obtain the approved application and source-dependency inventory from the
   owning release record. For each source, record the canonical HTTPS Git
   repository, authorized visibility, full branch or tag ref, commit ID and tree
   ID. Use the owning repository or an explicitly approved custody repository.
   An approved Stage branch may qualify before a merge to main.
2. From an authenticated, fresh remote read, verify repository identity and
   visibility. Fetch the named ref into a clean isolated repository using an
   identity authorized for release review. Verify its resolved commit
   (`git rev-parse FETCH_HEAD^{commit}`) and tree
   (`git rev-parse FETCH_HEAD^{tree}`). For an annotated tag, verify the tag
   binding and peeled commit. A local object, cached tracking ref, commit URL
   alone, or access with the builder's credentials alone cannot establish that
   the release reviewer can retrieve it. If a branch has advanced, use an
   approved stable ref for the exact commit and repeat the readback.
3. Verify that the build uses the retrieved sources and clean committed
   checkouts. Record dependency locks and the digest of a canonical build-input
   manifest covering the recipe, toolchain, pinned archives and any reproducible
   generated inputs. Generated inputs may be separately manifested when they
   derive from reviewed, pinned inputs. Uncommitted application or dependency
   source blocks the release. Keep credentials out of evidence.
4. Retain the verified source manifest with the immutable build receipt.
   Include the source manifest's file SHA-256 and every deployed artifact's
   SHA-256, including OCI manifest and configuration digests for container
   releases and the archive checksum when used. Before deployment, repeat
   authenticated Git readback and compare independently measured artifact
   digests with the receipt.

## Offline consistency check

Use `scripts/check-release-source.py` with `--phase pre-build --manifest PLAN
--observed READBACK`. For `pre-deploy`, also supply `--receipt RECEIPT
--artifacts READBACK_DIGESTS`. The checker compares supplied evidence. Collect
authenticated observations independently and retain the refs, role/access
evidence and readback time in the owning release record.

- **Plan** has `schema: 1`, a `sources` map with an `application` entry and one
  entry per source-built dependency, a `locks` map of lock names to SHA-256 hex,
  and `inputs_sha256`. Each source has `repository`, `visibility`
  (`public`, `private`, or `internal`), `ref`, `commit`, and `tree`.
- **Readback** has matching `sources`, `locks`, and `inputs_sha256`. Each source
  entry adds the independently resolved `ref_commit` and sets
  `authenticated`, `ref_fetch_verified`, and `checkout_clean` to true only
  after the corresponding checks pass.
- **Receipt** has `source_manifest_sha256` for the exact plan bytes and an
  `artifacts` map of artifact names to lowercase SHA-256 hex. The independent
  artifact readback is a map in the same format. Use the immutable receipt and
  the observed artifacts from the actual deployment plan.

Missing, stale, inaccessible, or mismatched evidence blocks ordinary release.
An exact previously approved predecessor retains its owning rollback procedure,
including artifact identity, environment scope, readiness and recovery checks.
Reverify available provenance, disclose gaps, and follow that contract's approved
incident decision path if a gap affects recovery.
