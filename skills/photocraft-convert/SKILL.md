---
name: photocraft-convert
description: "Convert one image to a separate raster or layered file."
---
# photocraft-convert

Convert one image to a separate raster or layered file.

Required payload: input, output (different filenames); choose a supported raster or layered extension. Call the local MCP run_local_skill tool with name `photocraft-convert` and this payload. It only plans work. For approved local operator execution, follow docs/photocraft-integration.md. Do not run arbitrary CLI or engine commands; do not claim an image was modified unless the operator executes and verifies the output. Preserve source images, never overwrite, and use only authorized files.

Source interface: https://github.com/storytold/photocraft (MIT OR Apache-2.0; original adapter, no upstream source copied).
