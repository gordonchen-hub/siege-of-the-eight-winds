# Opening cinematic image assets

These project-bound bitmap keyframes were generated from the game's existing
九霄鎮嶽、九霄臨淵 and 九譽神州 reference images, then combined with six
user-provided source MP4 clips by `tools/build_opening_cinematic.ps1`.

Six moving clips are used for the meadow, strategy, battle, escape, vigil and
resolve beats. The redundant deathbed-token video was removed because the
preceding escape clip already reaches the bedside; the authored token-transfer
still remains immediately afterward. The user-provided
`opening_cinematic_score.m4a` is used only inside the rendered cinematic; menu
and battle music remain separate.

During in-game playback, the cut also triggers synchronized CC0 sword, armour,
bow, wound-impact, running-armour and token-transfer effects.  The final glass
break remains baked into the movie, followed by the intended silent hold.

The production prompts preserve the existing character identities and cover:

- the younger father and adolescent son training happily in a meadow;
- the eight nations converging on the central empire;
- the younger emperor's battlefield counterattack and poisoned-arrow wound;
- the son's battlefield escape with his wounded father;
- the deathbed transfer of the black-gold command token;
- grief turning into resolve in the rainy training courtyard;
- an all-night sword-training montage at dawn;
- the present-age lord's final sword slash into the viewer and screen fracture.

The revised cut replaces the premature eight-nation attack beat with
`02_imperial_war_council.png`: Crow kneels at the foot of the palace strategy
table and presents a sealed battle dispatch upward to the emperor, while
Lin-Yuan, Changchun and the four tower instructors take part in the council.
The eight-faction confrontation still uses `story/all_factions_watch_v1.png`
only after the deathbed token transfer, so the emperor dies before the
surrounding powers move against Lin-Yuan.

All generated keyframes intentionally contain no text or logos so the game can
reuse and localize them safely.

The opening title is a single synchronized bitmap so its illustration, Chinese
wordmark and the smaller English subtitle fade from blur to clarity together.
The final English subtitle is `SIEGE OF THE EIGHT WINDS`; its styling was
generated with the built-in image tool, isolated from the draft, and composited
onto the unchanged 1920x1080 title artwork.  Production prompt: add only that
exact compact italic pale-blue fantasy subtitle beneath `孤城八面風`, matching
the existing navy/electric-blue outline and preserving every other element.

The notice card is likewise baked into one bitmap so its icon, heading and
warning copy share exactly the same reveal timing.
