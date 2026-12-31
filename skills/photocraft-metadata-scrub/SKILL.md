---
name: photocraft-metadata-scrub
description: "Export a separate flat image without XMP, free-form text or EXIF."
---
# photocraft-metadata-scrub

Export a separate flat image without XMP, free-form text or EXIF.

Required payload: input, output (different flat raster filenames). Call the local MCP run_local_skill tool with name `photocraft-metadata-scrub` and this payload. It only plans work. For approved local operator execution, follow docs/photocraft-integration.md. Do not run arbitrary CLI or engine commands; do not claim an image was modified unless the operator executes and verifies the output. Preserve source images, never overwrite, and use only authorized files.

Source interface: https://github.com/storytold/photocraft (MIT OR Apache-2.0; original adapter, no upstream source copied).
