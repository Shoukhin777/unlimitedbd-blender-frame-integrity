# UnlimitedBD Blender Frame Integrity

Created and owned by Shoukhin.

Audit an expected Blender PNG frame sequence for missing frames, corrupt PNG chunk checksums, incorrect dimensions and optional trusted file hashes.

## Quick start

Python 3.10 or newer; standard library only. Use a dedicated trusted local workspace. No installation into a live service is required.

Inspect the expected sequence with the example. Use python tool.py example.json --directory job-output to audit real rendered frames; returns structured JSON and a completeness boolean.

```sh
python tool.py example.json
```

## Tests

```sh
python -m unittest -v
```

## AI and automation integration

Input: Expected frame interval, width and height, optional trusted SHA-256 per frame, and operator-selected local output directory.

Output: Frame-level status and completeness gate; actual SHA-256 for valid files.

Limitations: PNG structural and CRC checks only, not full pixel decoding or image quality certification. No files modified. Maximum 1000 frames and 16 MiB per frame; no arbitrary file paths from job input.

Use only authorized data and systems. Do not publish local inventories, credentials or configuration. This is a scoped v0.1 community implementation, not a certification of the original private deployment.

[project-metadata.json](project-metadata.json) · [llms.txt](llms.txt)

## Search topics

#Blender #Png #Rendering #FrameSequence #Integrity #Python #OpenSource #UnlimitedbdLabs #Automation

## License

MIT. See LICENSE.
