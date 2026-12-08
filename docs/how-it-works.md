# How it works

## Rendering

Clicking **Render** does this:

1. Finds the scene's `mset.RenderObject` (the **Render** object in the scene outliner).
2. Takes the camera of the focused viewport with `mset.getCamera()`.
   The Render object's own camera list is ignored on purpose, so you always get the view you're looking at.
3. Collects the enabled render passes from `RenderObject.renderPasses`, or uses `Full Quality` if none are enabled.
4. Builds one timestamp for the click (`YYYY-MM-DD_HH-MM-SS`) and one file name per pass,
   in `RenderObject.images.outputPath` (the Desktop if that's empty).
5. Calls, for each pass:

   ```python
   mset.renderCamera(path=..., transparency=images.transparency,
                     camera=<camera name>, viewportPass=<pass name>)
   ```

   `renderCamera` uses the Render object's current resolution, sampling and format settings
   when width, height and sampling are left at their defaults.

## Why not rename Toolbag's own renders?

The first version of this plugin watched the output folder and renamed every new
`tbrender_*` file Toolbag wrote. It worked, but:

- Toolbag's Python API has no event for "render finished". The only options are
  `onSceneLoaded`, `onSceneChanged`, `onRegainFocus`, `onPeriodicUpdate`, `onFrameUpdate` and
  `onShutdownPlugin`, so the folder had to be polled.
- The image viewer had already opened the file under its old name.

Rendering from the plugin is simpler and needs no background work.

## Why the window can't dock

`mset.UIWindow` only exposes `title`, `visible`, `width`, `height`, element layout
and `close()`. There is no docking or workspace API, and Toolbag doesn't let plugin
windows be dragged into the main layout.

## Why it can't start automatically

Toolbag has no setting to run a plugin at startup. Its embedded Python does run a
`sitecustomize.py` placed in the user `site-packages` folder
(`~/Library/Application Support/Marmoset Toolbag 5/site-packages`) when Toolbag starts, and
`import mset` works there. But no plugin is running yet at that point, and functions that
belong to a running plugin crash Toolbag instead of raising an error. `mset.getPluginPath()`
called from `sitecustomize.py` segfaults Toolbag 5 (build 5033) on startup.

Opening the plugin window and wiring up its buttons both need a running plugin, and the
API has no function to start one. So the plugin can't safely start itself from there.
**Don't put plugin code in `sitecustomize.py`.** Use the menu or the launcher below.

## Launcher (macOS)

`launcher/Toolbag (Timestamp Renders).applescript` starts the Toolbag executable directly
with the plugin's path as its first argument, which makes Toolbag run the plugin on launch.
It refuses to run if Toolbag is already open, because the plugin path would be ignored.
`install.sh` compiles it with `osacompile` into `~/Applications`.
