"""Report the active scene and optionally render a still without resaving the file."""
import json
import sys
from collections import Counter
from pathlib import Path

import bpy

scene = bpy.context.scene
render = scene.render
objects = list(scene.objects)
print(json.dumps({
    "file": bpy.data.filepath,
    "scene": scene.name,
    "camera": scene.camera.name if scene.camera else None,
    "engine": render.engine,
    "frames": [scene.frame_start, scene.frame_end],
    "counts": dict(Counter(obj.type for obj in objects)),
    "first_60_objects": [obj.name for obj in objects[:60]],
}, ensure_ascii=False, indent=2))

if "--" in sys.argv:
    output, = sys.argv[sys.argv.index("--") + 1:]
    path = Path(output).resolve()
    if path.suffix.lower() != ".png" or path.exists():
        raise ValueError("Provide a new PNG path for the preview")
    if not scene.camera:
        raise ValueError("Choose an active camera for the preview")
    path.parent.mkdir(parents=True, exist_ok=True)
    render.filepath = str(path)
    render.image_settings.file_format = "PNG"
    render.resolution_percentage = max(1, min(100, 128000 // max(render.resolution_x, render.resolution_y)))
    render.use_compositing = False
    render.use_sequencer = False
    if render.engine == "CYCLES":
        prefs = bpy.context.preferences.addons["cycles"].preferences
        if prefs.compute_device_type == "METAL":
            scene.cycles.device = "GPU"
        scene.cycles.samples = min(24, scene.cycles.samples)
        scene.cycles.use_denoising = True
    bpy.ops.render.render(write_still=True)
