# INTERNET NEVER DIES

**"Somewhere, We Are Still Online"**

An interactive TouchDesigner artwork exploring early-internet nostalgia through dreamy, mouse-reactive digital fragments. The piece blends Pinterest/Webcore/Dreamcore/Y2K/Frutiger Aero aesthetics with a soft digital-scrapbook look.

> Built and refined live in TouchDesigner via TDMCP. This repository stores the project code, generators, and preview captures.

## Concept

The work reimagines forgotten childhood memories on the early internet: floating icons, pastel skies, clouds, stickers, and poetic message windows that respond gently to cursor movement.

## Current Behavior

- **Mouse-reactive interaction**: Cursor movement attracts and swirls nearby elements; no click-based interaction required.
- **Calm visual direction**: Bright pastel palette, soft glow, low feedback, no digital noise.
- **State flow**: Current runtime logic transitions between **Nostalgia** and **Connection** based on mouse activity (`state_exec.py`). Glitch/collapse behavior has been removed from the active FX/state path.
- **Poetic messages**: Vintage window overlays reveal lines such as:
  - "Do you remember?"
  - "You have 1 unread memory."
  - "Connection lost."
  - "Somewhere, we are still online."
  - "The internet remembers you."
  - "Last seen: 2004."

## Preview Captures

| Nostalgia | Connection | System Collapse (archived) | Reconstruction (archived) |
|---|---|---|---|
| ![Nostalgia](previews/preview_Nostalgia.png) | ![Connection](previews/preview_Connection.png) | ![System Collapse](previews/preview_SystemCollapse.png) | ![Reconstruction](previews/preview_Reconstruction.png) |

*The System Collapse/Reconstruction previews are archived captures from an earlier iteration; current runtime behavior is tuned for calm Nostalgia/Connection.*

## Repository Layout

```text
projects/internet-never-dies/
  code/
    fx.glsl               # Post FX shader (glslmultiTOP pixel shader)
    icon_mat.glsl         # Icon material shader
    sim_exec.py           # Frame-start simulation logic (executeDAT)
    sim_callbacks.py      # Earlier scriptCHOP simulation callback version
    state_exec.py         # Frame-start state machine logic (executeDAT)
    state_callbacks.py    # Earlier scriptCHOP state callback version
    ui_exec.py            # Mouse-burst poetic UI window logic (executeDAT)
    gen_assets.py         # Procedural asset generator
    gen_bg2.py            # Dreamy pastel background generator
    gen_dialogs2.py       # Poetic dialog PNG generator
    gen_icons2.py         # Icon/sticker atlas generator
  previews/
    preview_*.png         # Captured output previews
```

## TouchDesigner Network (Live Project)

Main COMP: `/project1/INTERNET_NEVER_DIES`

Sub-components:
- `ASSETS` - backgrounds, icon atlas, cloud layers
- `INPUT` - mouse/select/speed channels
- `SIMULATION` - table/dat-to-CHOP simulation driven by `exec_sim`
- `STATE_MACHINE` - constant/execute state driven by `exec_state`
- `ICON_RENDER` - instanced icon rendering
- `DESKTOP_UI` - poetic message overlays/title
- `POST_FX` - feedback + GLSL post-processing
- `CONTROLS` - custom control parameters
- `OUT` - final output (`out_final`)

## Assets & Credits

- Generated procedural assets (icons/dialogs/backgrounds) were created with Python/Pillow scripts in `code/`.
- Cloud textures: [Clouds with Transparency](https://opengameart.org/content/clouds-with-transparency) by WickedInsignia, **CC0** (OpenGameArt).
- XP background photo: [Rolling hills of the Napa valley](https://commons.wikimedia.org/wiki/File:Rolling_hills_of_the_Napa_valley.jpg) by nigelpepper, **CC BY 2.0** (Wikimedia Commons), cropped/resized for use as background.
- XP-style icon pack: [Windows XP High Resolution Icon Pack](https://github.com/marchmountain/-Windows-XP-High-Resolution-Icon-Pack) by marchmountain, **CC0-1.0** (GitHub), used to build the 8x4 icon atlas.

## Notes

- `.toe`/`.tox` and large media files are intended to be tracked with Git LFS in this repo.
- Some paths in scripts are absolute to the original local TD/project setup and may need adjustment when reused.
