# Starfall Courier

A small Godot 4 starter game: pilot a ship around a starfield using **WASD**.
The project also includes a Python/Pillow procedural texture generator and a
headless build check.

## Get started

Open this folder in Godot 4.4.1 or newer, then press **F6** (or run the main
scene). In GitHub Codespaces, open the repository in a Codespace and launch
Godot from the integrated terminal:

```sh
godot --path .
```

The dev container installs Godot and the Python requirements for you.

## Procedural assets

Install the requirements and generate a small nebula texture:

```sh
python -m pip install -r requirements.txt
python tools/generate_nebula.py
```

The PNG is written to `assets/generated/nebula.png`, an ignored build artifact.
Use `--size 512` to choose another square size or `--output path/to/file.png`
to select a different output location.

## Graphics presets

Choose **Mobile**, **Performance**, or **Cinematic** from the in-game menu.
They adjust the default 2D texture filter and frame-rate cap to trade visual
quality for lower resource use. Mobile is capped at 30 FPS, Performance at
60 FPS, and Cinematic at 120 FPS.

## Checks

Run the focused Python tests and generate an asset locally:

```sh
python -m pip install -r requirements.txt
python -m unittest discover -s tests -v
python tools/generate_nebula.py --output /tmp/nebula.png
```

GitHub Actions also imports the Godot project and starts its main scene in
headless mode on pushes and pull requests.

## Exporting and assets

Install the matching Godot export templates, then use **Project → Export** to
add desktop, Web, Android, or iOS presets as the game matures. Platform SDKs
may be required. Blender assets can be added under `assets/`; keep source
models and textures modest in size. Codespaces usage includes active compute
time and storage, so avoid checking in large cinematic assets or generated
files.