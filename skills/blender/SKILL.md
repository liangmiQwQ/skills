---
name: blender
description: Use Blender and bpy on macOS only to create or edit 3D models, inspect .blend files, set up lighting and animation, render previews, or export formats such as GLB and STL.
---

# Blender for macOS

Use the Python interpreter embedded in Blender.app. Run the commands from the project directory. Set `SKILL_DIR` to the absolute directory containing this loaded `SKILL.md` and replace the example project paths with the actual ones.

```sh
BLENDER=/Applications/Blender.app/Contents/MacOS/Blender
SKILL_DIR="/absolute/path/to/blender"
SCENE="$PWD/outputs/model.blend"

# Build a scene using a project-specific script.
"$BLENDER" -b -Y --python-exit-code 1 -P "$PWD/work/build.py"

# Inspect a saved scene or render its active camera to a new PNG.
"$BLENDER" -b -Y "$SCENE" --python-exit-code 1 -P "$SKILL_DIR/scripts/scene.py"
"$BLENDER" -b -Y "$SCENE" --python-exit-code 1 -P "$SKILL_DIR/scripts/scene.py" -- "$PWD/outputs/preview.png"
```

For a new scene, clear the defaults with `bpy.ops.wm.read_factory_settings(use_empty=True)` if needed. Keep objects named and editable. Use `scene.cycles.device = 'GPU'` when Metal is configured. Save the project with `bpy.ops.wm.save_as_mainfile(filepath=...)` using an absolute path.

For edits, inspect the saved file first. Background processes cannot see unsaved changes in an open window. Pass the input file before `-P` and keep `-Y` to disable automatic execution of embedded scripts. Preserve unrelated objects, animation, linked data and settings. Save a new version unless the user asks to overwrite the original.

The [scene helper](scripts/scene.py) reports the active scene, object counts and up to 60 object names. Its optional preview uses the active camera, caps Cycles samples at 24 and skips compositing and sequencing. It leaves the saved project unchanged. Review the preview visually and use the requested settings for the final render.

For interactive review, run `open -n -a Blender --args -Y "$SCENE"` to open the saved project in a separate instance.
