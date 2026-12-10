# Content Production

<p align="center">
  <img src="assets/content-production-banner.svg" alt="Content Production - cinematic storytelling, 3D scenes, and finished video" width="100%">
</p>

**A complete agent-workflow toolkit for cinematic storytelling, 3D production,
video editing, motion graphics, sound, captions, and final delivery.**

## What this repository does

Content Production turns a brief into a reviewable production package:

```text
Brief → Story & approvals → Visual plan → Assets → Draft → Review → Final render
```

| Production area | Use it for |
|---|---|
| **Cinematic direction** | Narrative structure, timed beats, voiceover, evidence-based visuals, code-rendered films |
| **Video production** | Prompt-to-video, avatars, Remotion, FFmpeg, animation, media assembly, editing, audio |
| **Three.js production** | Procedural geometry, materials, lighting, environments, characters, vehicles, and physics |

## Main workflow

The orchestration skill is [`skills/content-production/SKILL.md`](skills/content-production/SKILL.md).

1. **Brief** - define audience, duration, format, platform, message, and constraints.
2. **Story** - produce the script and approval-ready beat sheet.
3. **Visual plan** - choose cinematic, motion-graphics, live-media, or Three.js scenes.
4. **Assets** - generate or collect footage, images, 3D assets, voice, and sound.
5. **Draft** - render a low-resolution or short draft with real timing.
6. **Review** - approve story, visuals, facts, music, credits, and brand constraints.
7. **Final** - edit, mix, caption, normalize, and export platform-specific versions.

## Skill collection

- `skills/cinematic/` - cinematic-film planning and code-rendered production.
- `skills/video-production/` - media generation, editing, motion, audio, and rendering.
- `skills/3d-production/` - Three.js and WebGPU scene-building specialists.
- `skills/content-production/` - the combined routing and delivery workflow.

## Getting started

Open [`skills/content-production/SKILL.md`](skills/content-production/SKILL.md) and
give the agent:

- the production brief;
- target duration and aspect ratio;
- audience and platform;
- factual or brand constraints;
- available assets and output requirements.

## License

This repository is licensed under the GNU Affero General Public License v3.0
because one of its integrated production sources is AGPL-3.0 licensed.

See [`ATTRIBUTION.md`](ATTRIBUTION.md) for upstream source information.
