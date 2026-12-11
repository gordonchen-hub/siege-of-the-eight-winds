# Tower Defence Asset Pack

Generated with the built-in image generation tool.

## Ready-to-use assets

- `level_1_straight.png` - 1920x1080 first chapter straight road map with aligned build circles.
- `map_valley_1920.png` - older 1920x1080 valley map background.
- `map_valley.png` - original generated 16:9 map source.
- `fortress.png` - transparent player fortress/base sprite.
- `arrow_tower.png` - arrow tower level 1.
- `arrow_tower_2.png` - arrow tower level 2.
- `arrow_sniper.png` - arrow tower level 3 sniper branch.
- `arrow_triple.png` - arrow tower level 3 triple-shot branch.
- `arrow_piercing.png` - arrow tower level 3 armor-piercing branch.
- `cannon_tower.png` - cannon tower level 1.
- `cannon_tower_2.png` - cannon tower level 2.
- `cannon_lightning.png` - cannon tower level 3 lightning branch.
- `cannon_ice.png` - cannon tower level 3 ice branch.
- `cannon_tar.png` - cannon tower level 3 tar branch.
- `magic_platform.png` - magic platform level 1 with wizard.
- `magic_platform_2.png` - magic platform level 2.
- `magic_platform_3.png` - magic platform level 3.
- `barracks.png` - soldier barracks level 1.
- `barracks_2.png` - soldier barracks level 2.
- `barracks_3.png` - soldier barracks level 3.
- `friendly_guard.png` - friendly guard spawned by barracks.
- `enemy_ground.png` - standard shield/axe road enemy.
- `enemy_sword.png` - sword-wielding road enemy.
- `enemy_flying.png` - sky-lane enemy.
- `enemy_thief.png` - fast thief enemy.
- `level_2_winding.png` - Chapter 2 long S-shaped forest road and five smaller build pads.
- `level_3_twin_paths.png` - older Chapter 3 draft with two separate roads.
- `level_3_merged_gate.png` - Chapter 3 battlefield where both roads merge before one shared gate, with nine build pads.
- `magic_chain_3.png` - magic platform level 3 chain-lightning specialization.
- `magic_stasis_3.png` - magic platform level 3 time-stasis specialization.
- `level_4_red_sand.png` - Chapter 4 desert canyon with one long S-shaped road, one gate, and nine build pads.
- `level_5_frost_confluence.png` - Chapter 5 frozen battlefield with three entrances merging into one road and one gate.
- `level_4_grass_s_curve.png` - Chapter 4 grassland S-road battlefield.
- `level_5_grass_confluence.png` - Chapter 5 grassland boss battlefield with three roads merging at one gate.
- `menu_campaign_bg.png` - 16:9 campaign/menu background with open layout space on the left.
- `enemy_boss_warlord.png` - transparent Chapter 5 black-steel warlord boss and recruitable ally.
- `enemy_wolf.png` - transparent grassland wolf pack enemy.
- `enemy_lion.png` - transparent desert lion regional enemy art.
- `enemy_polar_bear.png` - transparent armored ice bear regional enemy art.
- `enemy_boss_desert_princess.png` - transparent Chapter 10 human boss/recruit art: the red-armored Sand-Sea princess with a very slender longsword.
- `level_1_extended.png` - Chapter 1 full-width grassland road with four smaller build pads.
- `thief_drop.png` - clickable thief loot drop.
- `range_circle.png` - transparent attack range overlay.
- `projectile_arrow.png`, `projectile_cannon.png`, `projectile_magic.png` - visible attack projectile sprites.
- `projectile_arrow_real.png` - transparent full medieval arrow projectile with steel head, wooden shaft, and feather fletching; rotates toward its moving target in combat.
- `asset_preview.png` - contact sheet preview only.

## Story and dialogue assets

- `story/cover.png` - storm-lit royal capital title background with right-side hero staging space.
- `story/throne_hall.png` - black-basalt, black-gold dragon throne hall for `霸星隕落`.
- `story/world_map.png` - nine-region parchment map of 九譽神州; precise country and capital labels are rendered by Ren'Py.
- `story/coalition_camp.png` - Eight-Nation Coalition night encampment outside 聖京雄關.
- `story/sacred_pass.png` - blood-red dawn battlement scene on 聖京雄關.
- `story/hero_*.png` - 九霄臨淵 neutral, blink, sorrow, and determined expressions.
- `story/emperor_*.png` - 九霄鎮嶽 cold, coughing, and final closed-eye expressions in black-gold nine-dragon armor.
- `story/sage_*.png` - 長春真人 gentle, serious, and coughing expressions.
- `story/enemy_*.png` - 魘刃 calm, raging, and wounded expressions.
- `story/warlord_stern.png`, `story/warlord_remorse.png`, `story/warlord_resolved.png` - Chapter 5 black-steel commander story poses: guarded, deceived/remorseful, and oath-taking.
- `story/princess_proud.png`, `story/princess_reflective.png`, `story/princess_resolved.png` - Chapter 10 red-armored princess story poses: proud, reflective, and resolved alliance.
- `story/vampire_elizabeth_smirk.png`, `story/vampire_elizabeth_warning.png`, `story/vampire_elizabeth_angry.png` - Elizabeth's public expressions for her sisters, retainers, and enemies.
- `story/vampire_elizabeth_shocked.png`, `story/vampire_elizabeth_tearful.png`, `story/vampire_elizabeth_coffee.png` - protagonist-only expressions. Elizabeth may show these vulnerable reactions only while speaking directly with Lin-Yuan; never use them in conversations with Carmilla, Lilith, retainers, or other characters.

The story environments and character sheets were created with the built-in
image generation tool. Environment prompts requested original hand-painted
16:9 tactical-RPG backgrounds with clear left/right portrait staging areas and
no text or UI. Character sheets used flat chroma-key backgrounds, then local
soft-matte removal and per-expression splitting.

The Chapter 10 princess was also created with the built-in image generation
tool. Its prompt requested a fully human, handsome young princess-general in
deep-crimson royal plate armor with restrained gold trim, a complete extremely
slender sword, tactical-RPG rendering matching the existing cast, and a flat
green chroma-key background. The final sprite uses local soft-matte removal;
the original keyed source is preserved as
`source_chroma/enemy_boss_desert_princess_green.png`.

The Chapter 5 and Chapter 10 dialogue-expression sheets were created with the
built-in image generation tool using their existing combat portraits as strict
identity references. Each prompt requested three separated full-body story
poses on uniform chroma green while preserving the same face, armor, cape, and
weapon. The keyed sheets are preserved as
`source_chroma/boss_warlord_expressions_green.png` and
`source_chroma/boss_desert_princess_expressions_green.png`; the six dialogue
sprites use local soft-matte removal.

## Source files

The `source_chroma/` folder contains the original chroma-key images used to
produce the transparent PNGs. Keep these if you want to redo transparency,
crop, scale, or color adjustments later.

## Current gameplay wiring

- `game/tower_defence_assets.rpy` defines all image names and transforms.
- `game/tower_defence_game.rpy` contains the playable prototype logic.
- `game/script.rpy` starts at a chapter/menu screen, then enters the tower defense battle.

Previous unused heavy enemy assets were removed from active assets and code.


## Gameplay-sized assets

Files ending in `_game.png` are cropped and resized versions used by Ren'Py during play. The original high-resolution generated PNGs are kept as source art, but the game now displays the `_game.png` files so enemies, soldiers, towers, projectiles, and hit effects are readable on the 1920x1080 map.
