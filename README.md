# UnlimitedBD Cinematic Color Pipeline

Created and owned by Shoukhin.

Plan explicit scene-linear EXR and display-referred Rec.709 Blender-to-Resolve color handoffs and detect inconsistent transform chains.

## Quick start

Python 3.10 or newer; standard library only. Use a dedicated trusted local workspace. No installation into a live service is required.

Use the fixture to audit declared transform chains. For read-only Resolve observation use --inspect in an environment configured with the installed scripting module. Check the actual Blender view transform and Resolve input/output color settings before delivery. This tool never writes color settings.

```sh
python tool.py example.json
```

## Tests

```sh
python -m unittest -v
```

## AI and automation integration

Input: Declared source type, source color space, display transform status, working/output space and transform chain.

Output: Compatibility gate, explicit issues and a read-only Resolve color-setting observation adapter.

Limitations: Does not perform OCIO transforms or grade footage. Color space declarations must be independently verified from media metadata and the actual configuration. Resolve setting keys may be unsupported; null values are not treated as proof. No project settings modified.

Use only authorized data and systems. Do not publish local inventories, credentials or configuration. This is a scoped v0.1 community implementation, not a certification of the original private deployment.

[project-metadata.json](project-metadata.json) · [llms.txt](llms.txt)

## Search topics

#ColorManagement #Openexr #Ocio #DavinciResolve #Blender #Python #OpenSource #UnlimitedbdLabs #Automation

## License

MIT. See LICENSE.
