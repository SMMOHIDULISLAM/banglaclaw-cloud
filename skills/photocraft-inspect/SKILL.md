---
name: photocraft-inspect
description: "Inspect image dimensions, color mode, layer metadata and font warnings."
---
# photocraft-inspect

Inspect image dimensions, color mode, layer metadata and font warnings.

Required payload: input (one image filename). Call the local MCP run_local_skill tool with name `photocraft-inspect` and this payload. It only plans work. For approved local operator execution, follow docs/photocraft-integration.md. Do not run arbitrary CLI or engine commands; do not claim an image was modified unless the operator executes and verifies the output. Preserve source images, never overwrite, and use only authorized files.

Source interface: https://github.com/storytold/photocraft (MIT OR Apache-2.0; original adapter, no upstream source copied).
