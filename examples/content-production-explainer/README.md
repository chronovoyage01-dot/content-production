# Content Production — 30-second cinematic explainer

A runnable, code-rendered explainer built with the repository's cinematic-film engine. Its
visuals are original procedural graphics; no external images or music are needed. The narration
is a local scratch voice so that the scene follows real line timings. The project targets 30
seconds; the render commands fail visibly if the narration or renderer prerequisites are missing.

## Requirements

- Python 3.9 or newer
- `skia-python`, `numpy`, and `Pillow`
- FFmpeg with `ffprobe`, `libx264`, `loudnorm`, and `sidechaincompress`
- Windows SAPI (built into Windows) for `sapi-tts.ps1`; on other systems, `espeak-ng` or macOS `say`
- Run commands from the repository root

Install the Python dependencies in the environment you use for this repository:

```powershell
python -m pip install skia-python numpy pillow
```

Check the renderer prerequisites:

```powershell
python .\skills\cinematic\scripts\check_setup.py
```

On Windows, the setup checker may report that its optional `say`/`espeak-ng` voice is absent;
use the included SAPI script instead.

## Build narration, timings, and beat sheet

Run the following in PowerShell from the repository root. `sapi-tts.ps1` uses the installed
Windows speech voice locally; it does not contact a hosted service.

```powershell
$Project = ".\examples\content-production-explainer"
& "$Project\sapi-tts.ps1"
python .\skills\cinematic\scripts\split_takes.py --project $Project
python .\skills\cinematic\scripts\build_narration.py --project $Project --target 30 --tail 2
python .\skills\cinematic\scripts\make_beats.py --project $Project
```

`build_narration.py` keeps its tempo change within the cinematic tool's supported range. The
two-second tail leaves room for the closing pull-back. If it reports that the requested
30-second target would distort the voice, shorten the narration and rebuild it. The timed
`beats.md` is generated from the actual voice, replacing the planning ranges in the starter sheet.

On macOS/Linux, install `espeak-ng` or use `say`, then run the equivalent sequence from the
repository root:

```bash
project="examples/content-production-explainer"
python3 skills/cinematic/scripts/tts_say.py --project "$project" --rate 165
python3 skills/cinematic/scripts/split_takes.py --project "$project"
python3 skills/cinematic/scripts/build_narration.py --project "$project" --target 30 --tail 2
python3 skills/cinematic/scripts/make_beats.py --project "$project"
```

## Render a draft preview

Generate the renderer's deterministic board textures, render a small set of stills for look
review, then the 30-second, 720p preview with narration:

```powershell
$Project = ".\examples\content-production-explainer"
python .\skills\cinematic\scripts\prep_assets.py --project $Project
python .\skills\cinematic\scripts\render.py --project $Project --probe 1.5,5,9,13,17,21,25,28 --size 1280x720
python .\skills\cinematic\scripts\render.py --project $Project --size 1280x720 --out out\preview.mp4 --audio audio\narration.m4a
```

The preview is written to `examples/content-production-explainer/out/preview.mp4`; probe stills
go to `out/probe/`. Inspect every still and watch the preview before approving story, timing,
visuals, or a final voice. The project deliberately stops at a reviewable draft.

## Project files

- `script.json` — narration, visual heroes, and fact notes
- `beats.md` — beat sheet and review-ready visual plan
- `scene.py` — the animated, code-generated board
- `approval-summary.md` — approval gates and current review state
- `credits.md` — asset and narration provenance
- `assets/README.md` — asset policy
