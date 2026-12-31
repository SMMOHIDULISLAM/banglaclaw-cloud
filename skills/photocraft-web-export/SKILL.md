---
name: photocraft-web-export
description: "Export a separate web image with optional quality and privacy metadata settings."
---
# photocraft-web-export

Export a separate web image with optional quality and privacy metadata settings.

Required payload: input, output (PNG/JPEG/WebP), optional integer quality for JPEG/WebP. Call the local MCP run_local_skill tool with name `photocraft-web-export` and this payload. It only plans work. For approved local operator execution, follow docs/photocraft-integration.md. Do not run arbitrary CLI or engine commands; do not claim an image was modified unless the operator executes and verifies the output. Preserve source images, never overwrite, and use only authorized files.

Source interface: https://github.com/storytold/photocraft (MIT OR Apache-2.0; original adapter, no upstream source copied).
