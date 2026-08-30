---
name: blender-cli
description: Use when headless Blender rendering, batch conversion, or Python-driven scene processing is required. Do not use for interactive GUI modeling or ordinary image and video conversion handled by dedicated media tools.
---

# Blender CLI

## Distribution Guardrails

- Confirm the authenticated identity and target scope (account, project, region, workspace, or environment) before any mutation.
- Start with read-only inspection. If the current request does not already authorize the exact target and action, show the planned command before writes, deploys, deletes, purchases, messages, calls, or public exposure.
- Installing the external CLI is a separate action. Do not run bootstrap/install-tool.sh unless the user asks for installation and approves any package-manager or system changes.
- Keep credentials out of prompts, command arguments, logs, shell history, and commits. Never print tokens or secret values.
- Do not run commands that reveal or mint credentials in agent-visible output. Have the user create or retrieve secrets in a trusted terminal or provider console and store them directly in a secret manager.
- Browser/device login and reused browser profiles are credentialed access. Confirm the signed-in account and tenant before relying on them.
- Preserve the user's requested tool choice; do not replace a requested connector, MCP server, or API with this CLI without agreement.

3D creation suite with full command-line interface. Render scenes, batch process, and run Python scripts headlessly.

- **Official site:** https://www.blender.org
- **Docs:** https://docs.blender.org/manual/en/latest/advanced/command_line/arguments.html

## Common Commands

### Rendering
```bash
blender -b scene.blend -o /tmp/frame_ -f 1                    # Render frame 1
blender -b scene.blend -o /tmp/frame_ -s 1 -e 250 -a          # Render animation (frames 1-250)
blender -b scene.blend -o /tmp/render.png -f 1 -F PNG          # Render as PNG
blender -b scene.blend -o /tmp/render_ -F OPEN_EXR -a          # Render as OpenEXR
```

### Engine Selection
```bash
blender -b scene.blend -E CYCLES -f 1                          # Render with Cycles
blender -b scene.blend -E BLENDER_EEVEE_NEXT -f 1              # Render with EEVEE
```

### Resolution
```bash
blender -b scene.blend -o /tmp/out -x 1920 -y 1080 -f 1       # Custom resolution
```

### Python Scripting
```bash
blender -b --python script.py                                   # Run Python script
blender -b scene.blend --python script.py                       # Run script on file
blender -b --python-expr "import bpy; print(bpy.data.objects.keys())"  # Inline Python
```

### File Conversion
```bash
# Import/export via Python script
blender -b --python-expr "
import bpy
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.fbx(filepath='model.fbx')
bpy.ops.wm.save_as_mainfile(filepath='model.blend')
"

# Export to glTF
blender -b model.blend --python-expr "
import bpy
bpy.ops.export_scene.gltf(filepath='model.glb', export_format='GLB')
"
```

### Scene Info
```bash
blender -b scene.blend --python-expr "
import bpy
for obj in bpy.data.objects:
    print(f'{obj.name}: {obj.type}')
"
```

## Agent Best Practices

- Always use `-b` (background) flag for headless/CLI operation
- Use `-o` to set output path, `-f` for single frame, `-a` for animation
- Use `--python` or `--python-expr` for automation and batch processing
- Use `-F` to set output format: PNG, JPEG, OPEN_EXR, FFMPEG
- CYCLES is higher quality but slower; EEVEE is faster for previews
- Use `--python-text` to run a text block already in the .blend file
- Check Blender's Python API docs for scripting: https://docs.blender.org/api/current/

## Example Workflows

### Batch render a scene
```bash
blender -b scene.blend -E CYCLES -o /tmp/renders/frame_ -s 1 -e 100 -a
```

### Convert FBX to glTF
```bash
blender -b --python-expr "
import bpy
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.fbx(filepath='input.fbx')
bpy.ops.export_scene.gltf(filepath='output.glb', export_format='GLB')
"
```
