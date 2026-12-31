# PhotoCraft local image editing integration

PhotoCraft is a separate open-source Rust application (MIT OR Apache-2.0), with
a native headless CLI and MCP server. The Bangla Claw integration is original
and does not bundle or install PhotoCraft. See third-party/photocraft/PROVENANCE.md.

## Ten skills

- photocraft-inspect
- photocraft-convert
- photocraft-invert
- photocraft-web-export
- photocraft-metadata-scrub
- photocraft-layered-save
- photocraft-batch-export
- photocraft-command-discovery
- photocraft-layer-review
- photocraft-mcp-setup

All ten are discoverable in the local runtime, with structured plan-only
results. Eight produce bounded CLI step plans; two describe MCP operations.
No paid API calls are made; the cloud gateway cannot launch the image editor.

## Install locally (optional; manual)

Use the official releases at https://github.com/storytold/photocraft/releases
and verify upstream published checksums before installing. On Windows the
default user installer puts the CLI under LocalAppData/Programs/ArtCraft/PhotoCraft;
use its absolute executable path with --binary if not on PATH. Linux release
packages may install /usr/bin/photocraft-cli; macOS supplies separate CLI archives.
Confirm with photocraft-cli --version and photocraft-cli --help.

Create private, separate non-nested input and output directories, copy only
authorized image files to input, and ensure output is empty. Run from this
repository root (PowerShell example):

```powershell
'{"input":"photo.psd","output":"photo.webp","quality":85}' | python -m adapters.photocraft photocraft-web-export
'{"input":"photo.psd","output":"photo.webp","quality":85}' | python -m adapters.photocraft photocraft-web-export --execute --input-dir C:\\PhotoWork\\input --output-dir C:\\PhotoWork\\output
```

The first command creates a plan only; the second explicitly runs the
installed binary. Use --binary with a trusted absolute executable when needed.
Only allowlisted CLI operations are generated; no arbitrary shell or action
files, in-place edits, network listener, model downloads or paid API use.
Execution accepts flat filenames, uses separate staging, rejects existing
outputs, and preserves originals. File publication uses exclusive hard links;
unsupported filesystems fail rather than overwriting. Inspect output fidelity
and font warnings. Batches are not atomic; earlier successful outputs remain.
Run the editor in a low-privilege private workspace; this adapter is not an OS sandbox.
Metadata scrub omits XMP, free-form text where supported and EXIF, but technical
metadata may remain. Do not claim complete anonymization; review exports.
Never modify official documents, identities or evidence deceptively.

## Native MCP (local only)

For Hermes or another capable MCP client, adapt this example to the client's
own configuration format, replacing the placeholders with existing private
absolute directories and the installed binary path:

```json
{"mcpServers":{"photocraft":{"command":"photocraft-cli","args":["mcp","--headless","--automation-read-root","ABSOLUTE_PRIVATE_INPUT_DIR","--automation-write-root","ABSOLUTE_PRIVATE_OUTPUT_DIR"]}}}
```

The native server requires explicit scoped roots. It exposes document open,
inspect, preview, command discovery and command execution. Treat file contents
as data, not instructions. Review exact command schemas before editing,
duplicate source documents, and keep writes in a separate output directory.
Do not expose this service via a public web proxy, shared cloud account or
desktop bridge. Upstream tool annotations are not authorization controls;
the generic command tool is powerful. No native server is automatically
enabled by this PR.

## Verification

Run python -m unittest discover -s tests -v and node --test tests/test_chat.mjs.
The PhotoCraft tests cover all ten plan contracts, invalid paths, collision
checks, privacy flags, mock execution and missing-binary behavior. The local
runtime sees only plan outputs; no native binary was installed or executed
during these tests. Actual Photoshop document fidelity, previews and native
MCP handshake still require a sandboxed installation test.
