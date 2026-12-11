# Tower Defence Audio Pack

Ambience, elemental effects, story effects, and the legacy prototype audio were
procedurally synthesized for this project. Active interface, physical combat,
event sounds, and background music use the CC0 assets documented below.

## Active CC0 sound effects

All active files in `sfx_cc0/` are released under the
[Creative Commons Zero 1.0 Universal license](https://creativecommons.org/publicdomain/zero/1.0/).
Attribution is not legally required, but source names are retained for provenance.

| Source pack or track | Local files and game use | Source |
| --- | --- | --- |
| Kenney “Interface Sounds” | `select_007.ogg` (hover), `click_003.ogg` (click), `back_003.ogg` (back), `error_007.ogg` (invalid action) | https://kenney.nl/assets/interface-sounds |
| Kenney “RPG Audio” | `handleCoins.ogg` (sell), `handleCoins2.ogg` (loot), `metalLatch.ogg` (soldier ready) | https://kenney.nl/assets/rpg-audio |
| Kenney “Impact Sounds” | Wood, metal, bell, punch, soft, and generic impacts used for building, upgrading, warnings, gate hits, melee hits, deaths, and arrow impacts | https://kenney.nl/assets/impact-sounds |
| Kenney “Music Jingles” | `jingles_HIT15.ogg` (wave start), `jingles_STEEL15.ogg` (blueprint unlock) | https://kenney.nl/assets/music-jingles |
| artisticdude “Battle Sound Effects” | `bow_shot.wav` (real bow release), `sword_swish.wav` (weapon swing) | https://opengameart.org/content/battle-sound-effects |
| Till Behrend / TinyWorlds “Glass Break” | `glass_breaking.wav` (opening screen-shatter impact) | https://opengameart.org/content/glass-break |
| cynicmusic “Victory Fanfare Short” | `victory_fanfare.wav` (chapter victory) | https://opengameart.org/content/victory-fanfare-short |
| Robin Lamb “Game Over Dark Short Music Clips” | `defeat_dark.ogg` (chapter defeat) | https://opengameart.org/content/game-over-dark-short-music-clips |

Downloaded on 2026-07-19.

## Legacy synthesized sound effects

The original synthesized files remain available for rollback but are no longer
used for the interface, construction, physical attacks, deaths, or chapter result:

- `ui_hover.wav`, `ui_click.wav`, `ui_back.wav`
- `build.wav`, `upgrade.wav`, `specialize.wav`, `sell.wav`, `error.wav`
- `wave_start.wav`, `batch_warning.wav`, `gate_hit.wav`
- `loot_drop.wav`, `blueprint_unlock.wav`, `victory.wav`, `defeat.wav`
- `arrow_shot.wav`, `arrow_hit.wav`, `sword_slash.wav`, `enemy_attack.wav`
- `soldier_spawn.wav`, `soldier_die.wav`, `enemy_die.wav`

## Active synthesized battle and elemental effects

- `cannon_shot.wav`, `cannon_explosion.wav`
- `magic_shot.wav`, `magic_hit.wav`
- `tar_splash.wav`, `ice_hit.wav`, `lightning.wav`, `stasis.wav`

## Story presentation

- `dialogue_tick.wav` - soft per-character dialogue reveal tick.
- `story_thunder.wav` - extended low thunder for royal deaths and major revelations.
- `generate_story_audio.py` - deterministic source generator for the story sound effects and legacy sorrow loop.

The story cue names below reuse existing licensed assets at reduced volume. They
are narrative punctuation, not new downloaded files:

| Story cue | Local source | Intended use |
| --- | --- | --- |
| `document` | CC0 `metalLatch.ogg` | A report, letter, seal, or physical clue is produced |
| `reveal` | CC0 `impactBell_heavy_001.ogg` | A major contradiction or hidden actor is exposed |
| `blade` | CC0 `sword_swish.wav` | A weapon is drawn or a decisive strike begins |
| `impact` | CC0 `impactMetal_medium_003.ogg` | A heavy weapon clash or armored blow lands |
| `shatter` | Project-synthesized `cannon_explosion.wav` | A tank, barrier, or large object breaks |
| `seal` | CC0 `jingles_STEEL15.ogg` | An alliance, reward, or solemn promise is confirmed |

Royal death still combines `story_thunder.wav` with the active sorrow track;
reveals may transition into the active boss track, while `seal` returns to the
resolved-story theme.

## Map ambience

- `ambient_grass.wav`, `ambient_forest.wav`, `ambient_magic.wav`
- `ambient_desert.wav`, `ambient_frost.wav`

## Active background music

### Victory presentation added 2026-10-19

- `sfx_cc0/victory_brass_fanfare.ogg`: "Just a random fanfare" by
  Julie Damsgaard / Spring Spring, CC0.
  Source: https://opengameart.org/content/just-a-random-fanfare
- `music_victory_orchestral.mp3`: "Treasure Hunter" by TAD, CC0.
  Source: https://opengameart.org/content/treasure-hunter

These are licensed recordings, not newly composed or synthesized music.
On the final father-son strike, the fanfare plays once on the music channel,
then queues the orchestral loop. The Chapter 25 aftermath retains that music,
including the farewell and final promise, without restarting the fanfare.
Major chapter victories (5, 10, 15, 20, and 30) reuse this sequence on the
results screen; ordinary chapter victories retain the existing short jingle.
The two recordings play sequentially, not on top of each other.

All active third-party music tracks are released under the
[Creative Commons Zero 1.0 Universal license](https://creativecommons.org/publicdomain/zero/1.0/).
They may be used and modified in commercial games without required attribution.
Credits are retained here as a courtesy and for provenance.

| Game use | Local file | Track and author | Source |
| --- | --- | --- | --- |
| Title, menus, and resolved story beats | `music_main_theme_epic.mp3` | “Last Journey” by Crocdent | https://opengameart.org/content/last-journey |
| Chapters 1–5 battle | `music_grass_battle_epic.ogg` | “Hope (Orchestral Battle Music)” by MintoDog | https://opengameart.org/content/hopeorchestral-battle-music |
| Chapters 6–10 battle | `music_desert_battle_epic.wav` | “Negev Fight Loop” by Dizzy Crow | https://opengameart.org/content/desert-calmness-and-fighting-orchestral-141 |
| Chapters 11–15 battle | `music_frost_battle_epic.mp3` | “Battle Theme” by Wolfgang_ | https://opengameart.org/content/battle-theme-0 |
| Boss battles and tense revelations | `music_boss_battle_epic.wav` | “Determined Pursuit” by Emma_MA | https://opengameart.org/content/determined-pursuit-epic-orchestra-loop |
| Death, loss, and regret | `music_sorrow_epic.ogg` | “Sadness” by Kistol | https://opengameart.org/content/sadness |

Downloaded from OpenGameArt on 2026-07-19.

### Additional CC0 candidate

- `music_frost_battle_epic.ogg` — “Icy Heights” by Écrivain:
  https://opengameart.org/content/icy-heights
  This quieter loop is retained as a possible future ice-field story or map theme,
  but is not currently referenced during combat.

## Legacy prototype loops

The following procedurally composed 22.05 kHz stereo WAV files remain in the
project for comparison and rollback, but are no longer referenced by the game:

- `music_main_theme.wav`
- `music_grass_battle.wav`
- `music_desert_battle.wav`
- `music_frost_battle.wav`
- `music_boss_battle.wav`
- `music_sorrow.wav`
