# Independent optional XAgent packages

Check the installed release's exports, declarations, implementation and tests
first. The following describes @xpell/agent 2.2.0 contract 1. A host can omit
the package entirely. There is no directory scan or automatic startup.

## Worked example — XChat

A chat package can ship a server factory and a separately imported browser
panel. Keep package.json, a lockfile, TS configs, README, license and tests
at the package root. Keep server/index.ts for the ESM factory. Optional
client/src holds a typed adapter, native XUI view and styles. Keep demo
bootstrap and synthetic fixtures outside the artifact allowlist. Use docs/
for versioned contracts. Add XVM assets only when an owning host explicitly
loads them. The browser design below is a package-level example under review.

- Export compiled server JS and declarations at the root. Give the browser
  its own subpath with declarations and an explicit CSS export. Keep Node
  imports out of the browser graph and DOM work out of server imports.
- Use exact compatible SDK peers and corresponding dev dependencies.
  @xpell/agent requires @xpell/node. Declare directly imported shared runtimes
  as peers, with optional peers for optional surfaces. Verify a single Core
  graph and all transitive peers in the installed consumer. External SDKs
  belong to their integration package.
- Import defineAgentPlugin and createAgentPluginRegistry from
  @xpell/agent/adk/plugins. Return a fresh definition per host with a stable
  lowercase kebab _id, exact _version, _contract 1, exact _peers, ordered
  _dependencies and separate _permissions._host and _permissions._agent
  arrays. A registration-only chat plugin needs empty grants and no tools.
- The trusted application attests _peers, registers dependencies first,
  sets explicit grants with setGrants, awaits start and checks availability.
  Use getContributions with registry readPolicy/actionPolicy when exposing
  tools or actions. Bind a trusted read context, call `project(context)`
  before `invoke`, and keep immediate authorization enabled. Call stop and dispose on shutdown. Honor the lifecycle
  abort signal. The registry executes trusted code in process. Keep clients
  and secrets inside host closures and authorize operations at execution.
- The public registry has no browser mount hook. A host may mount a panel
  explicitly in its active XVM view and dispose it on removal. Keep raw views
  data-only. A typed host adapter can supply paged history, stable turn IDs,
  abortable sends, optional progress, files and confirmation presentation.
  The host owns persistence, identity, model choice, admission, business
  execution and authorization. Render content safely and route commands
  through the existing runtime. Starter system apps remain a distinct seam.
- A future Google integration could supply authorized reads or durable
  actions through the same ADK. Treat provider setup and consent as future
  integration work. Never expose tokens in manifests, UI data or logs.

## Evidence before handoff

Verify a clean frozen install, typecheck, build, synthetic tests, mismatched
peer rejection, absent/present plugin paths, registration, start and cleanup.
Pack a real tarball, inspect its file list, install in an isolated consumer
and exercise each export with the supported Node and browser toolchains.
Check browser lifecycle, accessibility, errors and cancellation where
applicable. Record exact versions, commit, commands, results and limits.
Keep private evidence in authorized task records. Publication and deployment
require separate authorization.
