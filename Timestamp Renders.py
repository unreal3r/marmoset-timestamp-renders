"""
Timestamp Renders

Adds a "Render" button that renders the current viewport camera (with every enabled
render pass from the Render settings), saving each image as

    tbrender_<Camera>[_<Pass>]_YYYY-MM-DD_HH-MM-SS.<ext>

in the Render > Images output folder, so names never collide.
Resolution, format, transparency and denoise settings come from the scene's
Render object, the same as Toolbag's own Render button.
"""
import mset
import os
import re
import subprocess
import sys
from datetime import datetime

PREFIX = "tbrender_"
DEFAULT_PASS = "Full Quality"
EXT_FOR_FORMAT = {
    "JPEG": ".jpg",
    "PNG": ".png",
    "TGA": ".tga",
    "PSD": ".psd",
    "PSD (16-bit)": ".psd",
    "EXR (16-bit)": ".exr",
    "EXR (32-bit)": ".exr",
    "DDS (16-bit)": ".dds",
    "DDS (32-bit)": ".dds",
    "PFM (32-bit)": ".pfm",
}


def safe(name):
    return re.sub(r'[\\/:*?"<>|]+', "_", name).strip() or "Camera"


def unique(path):
    if not os.path.exists(path):
        return path
    stem, ext = os.path.splitext(path)
    n = 2
    while os.path.exists("%s-%d%s" % (stem, n, ext)):
        n += 1
    return "%s-%d%s" % (stem, n, ext)


def build_jobs(ro, stamp):
    """Returns [(path, camera_name, pass_name)] for one Render click."""
    out_dir = ro.images.outputPath or os.path.expanduser("~/Desktop")
    ext = EXT_FOR_FORMAT.get(ro.images.format, ".png")

    # Always the camera of the focused viewport, not the Render camera list.
    active = mset.getCamera()
    cams = [active.name if active is not None else ""]

    passes = [p.renderPass for p in ro.renderPasses if p.enabled] or [DEFAULT_PASS]

    jobs = []
    for cam in cams:
        for rp in passes:
            parts = [PREFIX + safe(cam or "Viewport")]
            if rp != DEFAULT_PASS or len(passes) > 1:
                parts.append(safe(rp))
            parts.append(stamp)
            path = unique(os.path.join(out_dir, "_".join(parts) + ext))
            jobs.append((path, cam, rp))
    return jobs


def find_render_object():
    for o in mset.getAllObjects():
        if isinstance(o, mset.RenderObject):
            return o
    return None


def render():
    ro = find_render_object()
    if ro is None:
        status.text = "No Render object"
        return
    out_dir = ro.images.outputPath or os.path.expanduser("~/Desktop")
    if not os.path.isdir(out_dir):
        status.text = "Output folder missing"
        return

    stamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    jobs = build_jobs(ro, stamp)
    done = 0
    for path, cam, rp in jobs:
        status.text = "Rendering %d/%d..." % (done + 1, len(jobs))
        try:
            mset.renderCamera(path=path, transparency=ro.images.transparency,
                              camera=cam, viewportPass=rp)
            done += 1
            mset.log("[Timestamp Renders] wrote %s\n" % path)
        except Exception as e:
            mset.err("[Timestamp Renders] failed %s: %s\n" % (path, e))
    if done == len(jobs):
        status.text = "Saved %d at %s" % (done, datetime.now().strftime("%H:%M:%S"))
    else:
        status.text = "%d of %d failed, see log" % (len(jobs) - done, len(jobs))


def open_folder():
    ro = find_render_object()
    out_dir = (ro.images.outputPath if ro else "") or os.path.expanduser("~/Desktop")
    if sys.platform == "win32":
        os.startfile(out_dir)
    else:
        subprocess.Popen(["open", out_dir])


# --- UI ---
window = mset.UIWindow("Timestamp Renders")
window.width = 230

render_button = mset.UIButton("Render")
render_button.onClick = render
window.addElement(render_button)

folder_button = mset.UIButton("Folder")
folder_button.onClick = open_folder
window.addElement(folder_button)
window.addReturn()

status = mset.UILabel("Ready")
window.addElement(status)

window.visible = True
mset.log("[Timestamp Renders] plugin started\n")
