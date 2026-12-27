# Install Xpell skills from a pinned checkout

Keep a full checkout of this repository at a reviewed commit, outside all Codex skill roots. Codex follows individual skill-directory symlinks under its [supported user and repository skill roots](https://learn.chatgpt.com/docs/build-skills#where-codex-loads-local-skills). The checkout supplies relative links to sibling skills, the workflow catalog, and runnable examples, even when you expose only some entries for discovery.

## Set up a new discovery root

Start in the Git project that will use the skills. Replace `REVIEWED_COMMIT` with the full approved Git SHA. If the checkout already exists, verify its origin, commit, and working tree before reusing it.

```sh
xpell_revision=REVIEWED_COMMIT
xpell_checkout="$HOME/xpell-skills-$xpell_revision"
xpell_project="$(git rev-parse --show-toplevel)"
xpell_discovery="$xpell_project/.agents/skills"

(
  set -eu
  git clone https://github.com/xpell-ai/skills.git "$xpell_checkout"
  git -C "$xpell_checkout" switch --detach "$xpell_revision"
  test "$(git -C "$xpell_checkout" rev-parse HEAD)" = "$xpell_revision"
)
```

For user-wide discovery use `xpell_discovery="$HOME/.agents/skills"` in the steps below. Use one discovery root for each skill. Check the picker for existing same-name entries in both user and project scopes, including any legacy skill roots that the runtime still scans.

For a **selected install**, link the skills you use. This set is an example for native server work. References to unlinked skills and examples remain readable from the pinned checkout, but the referenced skills enter the picker only if exposed in a discovery root.

```sh
(
  set -eu
  test -n "$xpell_project"
  test "$(git -C "$xpell_checkout" rev-parse HEAD)" = "$xpell_revision"
  mkdir -p "$xpell_discovery"
  for id in xpell-contract xpell-node; do
    test -f "$xpell_checkout/$id/SKILL.md"
    entry="$xpell_discovery/$id"
    test ! -e "$entry" && test ! -L "$entry" || exit 1
  done
  for id in xpell-contract xpell-node; do
    ln -s "$xpell_checkout/$id" "$xpell_discovery/$id"
  done
)
```

For a **full install**, use the same procedure with every top-level directory in the checkout that contains a `SKILL.md`. A discovery root that already contains the entire pinned Git checkout can keep that layout if it resolves every reference. A copy of a single Xpell engineering skill directory loses its sibling links. Use the symlinked selection for that case. The [standalone collaboration skill](aime-collaboration/INSTALLATION.md) has its own independent install path.

## Verify and upgrade

1. Start a fresh session in the intended project and check the skill picker or `skills/list`. Confirm the intended IDs, enabled states, and paths. A catalogue entry shows availability. Record actual skill and reference reads separately when executing the task.
2. Resolve the discovered file to its target in the pinned checkout. If working through the link path, enter the skill directory with `cd -P` before resolving a relative reference. Check that the sibling `SKILL.md` and example README open at that checkout. Use `git -C "$xpell_checkout" rev-parse HEAD` and `shasum -a 256` on the observed files to record versions. Check the example's package lock independently of the skill revision.
3. For an upgrade, prepare a new checkout at the approved commit. Record the old Git revision, path selectors, symlink targets, and dirty diffs first. Reconcile existing copies before changing discovery. Preserve any divergent directory or detached dirty checkout for review rather than resetting or overwriting it. Move a scope only after accounting for duplicate names and disabled selectors.
4. Switch only the managed symlinks you have verified, or qualify the new checkout in a separate project scope first. Keep the old checkout and link targets available for rollback. Start another fresh session and verify the target paths, hashes, references, and enabled states again before relying on the new revision.

Each developer verifies their own runtime. A Git push or merge requires a separate distribution step before these local files change.
