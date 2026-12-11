# Asset License Audit

Audit date: 2026-07-28

This file records the current licensing/provenance status for the active art,
music, and sound assets used by the tower-defence prototype. It is a practical
development audit, not legal advice.

## Short conclusion

- Active downloaded music and sound effects are documented as CC0 or include a
  CC0 option. They can generally be used, modified, and distributed in a
  commercial game without required attribution.
- One active desert music track is marked as a release-review yellow flag,
  because its source page says it uses recognizable musical subjects. It is
  fine for prototype work, but should be replaced or legally reviewed before a
  serious commercial release.
- Active synthesized audio was generated locally for this project.
- Active game/story images were generated for this project with the built-in
  image-generation tool, then locally cropped, keyed, or resized.
- Generated images are usable under OpenAI's content terms as output assigned
  to the user, but they do not come with a universal guarantee that no third
  party could ever raise an IP, likeness, trademark, or similarity concern.
- Any future image generated from a copyrighted reference image should be
  treated as higher-risk for commercial release unless the reference is owned,
  licensed, public-domain, or replaced by a clean original prompt.

## Active downloaded audio

The active downloaded audio inventory is maintained in:

- `game/audio/td/audio_manifest.md`

Current active sound-effect packs:

| Local use | Source | License status |
| --- | --- | --- |
| UI hover/click/back/error | Kenney Interface Sounds | Kenney states game assets on asset pages are public domain / CC0. |
| RPG coins and latch sounds | Kenney RPG Audio | Kenney CC0 source pack. |
| Impact, wood, metal, bell, punch, soft hit sounds | Kenney Impact Sounds | Kenney CC0 source pack. |
| Wave and blueprint jingles | Kenney Music Jingles | Kenney CC0 source pack. |
| Bow shot and sword swish | OpenGameArt “Battle Sound Effects” by artisticdude | Source lists multiple licenses including CC0; project uses the CC0 option. |
| Victory fanfare | OpenGameArt “Victory Fanfare Short” by cynicmusic | Source lists CC0. |
| Defeat sting | OpenGameArt “Game Over Dark Short Music Clips” by Robin Lamb | Source lists CC0. |

Current active background music:

| Local file | Source track | License status |
| --- | --- | --- |
| `music_main_theme_epic.mp3` | OpenGameArt “Last Journey” by Crocdent | CC0. |
| `music_grass_battle_epic.ogg` | OpenGameArt “Hope (Orchestral Battle Music)” by MintoDog | CC0. |
| `music_desert_battle_epic.wav` | OpenGameArt “Desert calmness and fighting (orchestral) [1:41]” by Dizzy Crow, using `Negev Fight Loop.wav` | CC0. |
| `music_frost_battle_epic.mp3` | OpenGameArt “Battle Theme” by Wolfgang_ | CC0. |
| `music_boss_battle_epic.wav` | OpenGameArt “Determined Pursuit (epic orchestra loop)” by Emma_MA | CC0. |
| `music_sorrow_epic.ogg` | OpenGameArt “Sadness” by Kistol | CC0. |

### Audio caution

CC0 removes copyright restrictions to the extent possible, but it does not
provide a warranty, legal defense, trademark clearance, patent clearance, or
publicity/privacy clearance. We should keep the source links and credits even
when attribution is not required.

### Release-review yellow flag

`music_desert_battle_epic.wav` is documented as CC0 on OpenGameArt, but the
source description says the asset was made for an unfinished fangame and uses
recognizable musical subjects. Because CC0 depends on the uploader actually
having the rights to dedicate the whole work, this track should be treated as
prototype-safe but not ideal for a polished commercial release. If the project
is going public, replace this desert loop with a cleaner CC0/original track.

## Synthesized audio

The following audio groups were generated locally for this project:

- Ambient loops: `ambient_grass.wav`, `ambient_forest.wav`,
  `ambient_magic.wav`, `ambient_desert.wav`, `ambient_frost.wav`
- Elemental and battle effects: cannon, magic, tar, ice, lightning, stasis
- Story effects: `dialogue_tick.wav`, `story_thunder.wav`
- Legacy prototype loops and effects kept for rollback

These have no external audio source dependency in the current audit.

## Image assets

The active image inventory is maintained in:

- `game/images/tower_defence/asset_manifest.md`
- `game/images/tower_defence/enemy_candidate_manifest.md`
- `game/images/td/reactions/README.md`

Current status:

| Asset group | Provenance | Current release posture |
| --- | --- | --- |
| Maps, towers, enemies, projectiles, UI/gameplay sprites | Built-in image-generation output plus local editing | Usable for prototype and internal builds. For commercial release, keep source records and review any art generated from reference images. |
| Story backgrounds and character portraits | Built-in image-generation output plus local chroma-key/crop/split work | Usable under OpenAI output terms, but similarity/reference-image risk should be reviewed before public commercial release. |
| Reaction emoji/sticker sheet | Original generated sheet requested with no text/logos/watermarks/platform emoji/copyrighted characters | Low-risk project original, but still AI output. |
| `source_chroma/` and `concepts/` folders | Source/candidate material retained for rework | Not automatically treated as release-ready; only active referenced files should ship. |

### Image caution

Generated output is not the same thing as “copyright-free with a warranty.”
OpenAI assigns its interest in output to the user, but the user remains
responsible for inputs and for ensuring the final asset does not violate law or
third-party rights. If an image was generated from a third-party screenshot,
anime/game portrait, social-media image, or copyrighted illustration, the safe
commercial route is to regenerate an original design from text-only prompts or
from references that we own or have licensed.

## Recommended release checklist

Before a public/commercial release:

1. Ship only active referenced image/audio files, not every concept or raw
   candidate in the repository.
2. Keep `game/audio/td/audio_manifest.md` and this audit in the project.
3. Add an in-game credits screen or `CREDITS.md` even where CC0 attribution is
   optional. This is courtesy, provenance, and future debugging insurance.
4. Regenerate or replace high-risk portraits that were made from non-owned
   reference images.
5. Do not market the AI-generated art as human-drawn.
6. If selling on Steam/mobile stores, do one final human IP pass over character
   silhouettes, logos, text, symbols, and any art derived from references.

## Source links checked

- OpenAI Terms of Use: https://openai.com/policies/terms-of-use/
- Creative Commons CC0 1.0 Universal: https://creativecommons.org/publicdomain/zero/1.0/
- Kenney support / license FAQ: https://kenney.nl/support
- Kenney Interface Sounds: https://kenney.nl/assets/interface-sounds
- Kenney RPG Audio: https://kenney.nl/assets/rpg-audio
- Kenney Impact Sounds: https://kenney.nl/assets/impact-sounds
- Kenney Music Jingles: https://kenney.nl/assets/music-jingles
- OpenGameArt FAQ: https://opengameart.org/content/faq
- Last Journey: https://opengameart.org/content/last-journey
- Hope (Orchestral Battle Music): https://opengameart.org/content/hopeorchestral-battle-music
- Desert calmness and fighting (orchestral) [1:41]: https://opengameart.org/content/desert-calmness-and-fighting-orchestral-141
- Battle Theme: https://opengameart.org/content/battle-theme-0
- Determined Pursuit: https://opengameart.org/content/determined-pursuit-epic-orchestra-loop
- Sadness: https://opengameart.org/content/sadness
- Battle Sound Effects: https://opengameart.org/content/battle-sound-effects
- Victory Fanfare Short: https://opengameart.org/content/victory-fanfare-short
- Game Over Dark Short Music Clips: https://opengameart.org/content/game-over-dark-short-music-clips
