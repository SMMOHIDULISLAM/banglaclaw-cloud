---
name: photocraft-command-discovery
description: "Discover installed engine command identifiers."
---
# photocraft-command-discovery

Discover installed engine command identifiers.

Required payload: empty JSON object. Call the local MCP run_local_skill tool with name `photocraft-command-discovery` and this payload. It only plans work. For approved local operator execution, follow docs/photocraft-integration.md. Do not run arbitrary CLI or engine commands; do not claim an image was modified unless the operator executes and verifies the output. Preserve source images, never overwrite, and use only authorized files.

Source interface: https://github.com/storytold/photocraft (MIT OR Apache-2.0; original adapter, no upstream source copied).
