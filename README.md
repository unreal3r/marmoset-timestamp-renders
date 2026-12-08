# Timestamp Renders for Marmoset Toolbag

A small [Marmoset Toolbag 5](https://marmoset.co/toolbag/) plugin that renders with the
date and time in the file name, so renders never overwrite each other or pile up as
`tbrender_Viewport_001.png`, `_002`, `_003`...

```
tbrender_Hero Cam_2026-12-08_17-23-05.png
tbrender_Hero Cam_Albedo_2026-12-08_17-23-05.png
```

It adds a compact **Timestamp Renders** window with two buttons:

| Button | What it does |
|---|---|
| **Render** | Renders the camera of the viewport you're looking through, once for every enabled render pass, into the Render > Images output folder. |
| **Folder** | Opens the output folder in Finder. |

Resolution, format, transparency and denoising all come from the scene's **Render**
settings, the same as Toolbag's own Render button.

Tested on Toolbag 5 (build 5033) on macOS.

## Install

```bash
git clone https://github.com/unreal3r/marmoset-timestamp-renders.git
cd marmoset-timestamp-renders
./install.sh
```

This copies `Timestamp Renders.py` into
`~/Library/Application Support/Marmoset Toolbag 5/plugins/` and builds an optional
launcher app, `~/Applications/Toolbag (Timestamp Renders).app`.
Use `./install.sh --no-launcher` to install only the plugin.

On Windows, copy `Timestamp Renders.py` into your Toolbag 5 user `plugins` folder by hand.
The launcher is macOS-only.

## Use

1. Restart Toolbag so it picks up the new plugin.
2. Open the window with **Edit > Plugins > Timestamp Renders**, or start Toolbag with the
   launcher app, which opens Toolbag with the plugin already running.
3. Look through the camera you want and click **Render**.

The status line shows progress, then `Saved 2 at 17:23:05`. Every file written is also
listed in Toolbag's log.

## File names

```
tbrender_<Camera>[_<Pass>]_YYYY-MM-DD_HH-MM-SS.<ext>
```

- `<Pass>` is added when you render more than one pass, or a pass other than Full Quality.
- Every image from one click shares the same timestamp.
- If a file with that name already exists (two clicks in the same second), `-2`, `-3`... is added.
- The extension follows the Render > Images format (`JPEG` → `.jpg`, `EXR (32-bit)` → `.exr`, ...).
  `Auto` falls back to `.png`.

## Limitations

- **Toolbag's own Render button is unchanged.** Toolbag has no setting for render file names
  and no plugin event for "a render finished", so timestamping only applies to renders started
  from this plugin's button.
- **The window floats.** Toolbag's plugin API can't dock plugin windows into the main
  layout, and Toolbag doesn't remember where you left one, so you'll position it each session.
- **No automatic start.** Toolbag has no setting to run a plugin at startup. Use the menu, or the launcher app.
  The launcher only works when Toolbag isn't already running, and opening Toolbag from its own icon
  or by double-clicking a scene skips it.
- **No image viewer pop-up.** Renders go straight to disk instead of opening in Toolbag's image viewer.
- **16-bit / 32-bit formats.** The file type is taken from the extension; check the bit depth of your
  first render if you use `PSD (16-bit)`, `EXR` or `DDS`.
- **Images only.** Videos and turntables still use Toolbag's own Render > Videos.

See [docs/how-it-works.md](docs/how-it-works.md) for the details and the API calls involved.

## License

[GPL-3.0](LICENSE)
