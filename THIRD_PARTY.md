# Third-party recordings and tools · 第三方音源与工具

The shots, choreography, orchestration, effects editing and mix were authored for this film.
The underlying individual recordings have their own provenance. All recordings listed here were
released under [CC0 1.0 Universal](https://creativecommons.org/publicdomain/zero/1.0/) by their contributors.
The project's MIT grant covers original work only. No recordings, fonts, libraries or binaries are bundled in the source tree.

画面、动作、配器、拟音剪辑与混音为本片创作。下列单音、触物声与现场录音由各自的提供者以 CC0 1.0 发布。项目 MIT 许可仅适用于原创部分。源码树不分发第三方采样、字体、库或可执行文件。

The tables map every input to the opening (title, v4.1) and/or ten acts (film, v4.0).
The exact download URLs, credited creators and SHA-256 of every file are also in the
[recording manifest](src/recordings.json). The build stops if a file changes.
The complete take selection and timings are in the score, sound cues and overture.

表中 title 为 4.8 秒片头，film 为 108 秒正片。逐文件来源、作者、校验值详见上方清单。构建会在录音校验不符时停止。

## Freesound · 现场录音

HQ MP3 recordings from the linked sound pages. Selected transients were cut, retimed, filtered, layered, positioned and sent to room returns. Names and CC0 status come from the acquisition records.

| Cue | Contributor | Original sound page | Use |
|---|---|---|---|
| page | OwlStorm | [Paper Sketchbook Page Flips 1](https://freesound.org/people/OwlStorm/sounds/320148/) | title + film |
| flutter | SoundsLikeFoley | [Paper Airborne Rustling](https://freesound.org/people/SoundsLikeFoley/sounds/472642/) | title + film |
| fold | WavJunction.com | [Office paper crumple folding handling.wav](https://freesound.org/people/WavJunction.com/sounds/456769/) | title + film |
| ruffle | Kievinay | [Paper Rattling.mp3](https://freesound.org/people/Kievinay/sounds/512410/) | title + film |
| keyboard | Alayan | [Mechanical keyboard](https://freesound.org/people/Alayan/sounds/395119/) | title + film |
| click | ApeinCave | [Computer Mouse Clicks - Single, Double and Soft Clicks](https://freesound.org/people/ApeinCave/sounds/855467/) | title + film |

## Kenney · 物件与动作

[Impact Sounds](https://kenney.nl/assets/impact-sounds), [Casino Audio](https://kenney.nl/assets/casino-audio) and [RPG Audio](https://kenney.nl/assets/rpg-audio) by Kenney, CC0 1.0.
We use the 48 kHz mono WAV conversions from [receptron/jinglescript](https://github.com/receptron/jinglescript/blob/413aa6daa58d6c32db9aa2b1aa331a4474550c62/samples/sfx/SOURCES.md) at `413aa6daa58d6c32db9aa2b1aa331a4474550c62`.
Its mapping describes trimming, high-pass filtering and normalization. Only the Kenney entries below are used.

| WAV | Kenney pack and original file | Use |
|---|---|---|
| [book-flip.wav](https://github.com/receptron/jinglescript/blob/413aa6daa58d6c32db9aa2b1aa331a4474550c62/samples/sfx/book-flip.wav) | rpg-audio/bookFlip2.ogg | film |
| [book-place.wav](https://github.com/receptron/jinglescript/blob/413aa6daa58d6c32db9aa2b1aa331a4474550c62/samples/sfx/book-place.wav) | rpg-audio/bookPlace1.ogg | film |
| [card-fan.wav](https://github.com/receptron/jinglescript/blob/413aa6daa58d6c32db9aa2b1aa331a4474550c62/samples/sfx/card-fan.wav) | casino-audio/card-fan-1.ogg | film |
| [card-place-1.wav](https://github.com/receptron/jinglescript/blob/413aa6daa58d6c32db9aa2b1aa331a4474550c62/samples/sfx/card-place-1.wav) | casino-audio/card-place-2.ogg | film |
| [card-place-2.wav](https://github.com/receptron/jinglescript/blob/413aa6daa58d6c32db9aa2b1aa331a4474550c62/samples/sfx/card-place-2.wav) | casino-audio/card-place-3.ogg | film |
| [cloth-1.wav](https://github.com/receptron/jinglescript/blob/413aa6daa58d6c32db9aa2b1aa331a4474550c62/samples/sfx/cloth-1.wav) | rpg-audio/cloth1.ogg | title + film |
| [cloth-2.wav](https://github.com/receptron/jinglescript/blob/413aa6daa58d6c32db9aa2b1aa331a4474550c62/samples/sfx/cloth-2.wav) | rpg-audio/cloth2.ogg | title + film |
| [die-throw.wav](https://github.com/receptron/jinglescript/blob/413aa6daa58d6c32db9aa2b1aa331a4474550c62/samples/sfx/die-throw.wav) | casino-audio/die-throw-3.ogg | title + film |
| [door-close-1.wav](https://github.com/receptron/jinglescript/blob/413aa6daa58d6c32db9aa2b1aa331a4474550c62/samples/sfx/door-close-1.wav) | rpg-audio/doorClose_1.ogg | title + film |
| [door-close-2.wav](https://github.com/receptron/jinglescript/blob/413aa6daa58d6c32db9aa2b1aa331a4474550c62/samples/sfx/door-close-2.wav) | rpg-audio/doorClose_3.ogg | title + film |
| [glass-clink.wav](https://github.com/receptron/jinglescript/blob/413aa6daa58d6c32db9aa2b1aa331a4474550c62/samples/sfx/glass-clink.wav) | impact-sounds/impactGlass_medium_001.ogg | film |
| [metal-clang.wav](https://github.com/receptron/jinglescript/blob/413aa6daa58d6c32db9aa2b1aa331a4474550c62/samples/sfx/metal-clang.wav) | impact-sounds/impactMetal_light_003.ogg | film |
| [punch-soft.wav](https://github.com/receptron/jinglescript/blob/413aa6daa58d6c32db9aa2b1aa331a4474550c62/samples/sfx/punch-soft.wav) | impact-sounds/impactSoft_heavy_001.ogg | film |

## VSCO 2 Community Edition · 单音与打击乐

[Versilian Studios and the VSCO community](https://github.com/sgossner/VSCO-2-CE/blob/440300901dfe9275fd84e0b7763af1f8443ae62e/Readme.txt) · [CC0 1.0](https://github.com/sgossner/VSCO-2-CE/blob/440300901dfe9275fd84e0b7763af1f8443ae62e/LICENSE) · revision `440300901dfe9275fd84e0b7763af1f8443ae62e`.

The engine chooses individual performances by pitch and articulation, edits note attacks and
releases, then applies tuning, dynamics, seating, EQ and room responses.
The tuning table describes a wider audition pool. Only the recordings below are fetched for this score.

| Recording | Use |
|---|---|
| [`Brass/F Horn/stac/MOHorn_stac_A#1_v2_rr1.wav`](https://github.com/sgossner/VSCO-2-CE/blob/440300901dfe9275fd84e0b7763af1f8443ae62e/Brass/F%20Horn/stac/MOHorn_stac_A%231_v2_rr1.wav) | film |
| [`Brass/F Horn/stac/MOHorn_stac_A2_v2_rr1.wav`](https://github.com/sgossner/VSCO-2-CE/blob/440300901dfe9275fd84e0b7763af1f8443ae62e/Brass/F%20Horn/stac/MOHorn_stac_A2_v2_rr1.wav) | film |
| [`Brass/F Horn/stac/MOHorn_stac_D2_v2_rr1.wav`](https://github.com/sgossner/VSCO-2-CE/blob/440300901dfe9275fd84e0b7763af1f8443ae62e/Brass/F%20Horn/stac/MOHorn_stac_D2_v2_rr1.wav) | film |
| [`Brass/F Horn/sus/MOHorn_sus_A#1_v2_1.wav`](https://github.com/sgossner/VSCO-2-CE/blob/440300901dfe9275fd84e0b7763af1f8443ae62e/Brass/F%20Horn/sus/MOHorn_sus_A%231_v2_1.wav) | film |
| [`Brass/F Horn/sus/MOHorn_sus_A2_v2_1.wav`](https://github.com/sgossner/VSCO-2-CE/blob/440300901dfe9275fd84e0b7763af1f8443ae62e/Brass/F%20Horn/sus/MOHorn_sus_A2_v2_1.wav) | film |
| [`Brass/F Horn/sus/MOHorn_sus_D2_v2_1.wav`](https://github.com/sgossner/VSCO-2-CE/blob/440300901dfe9275fd84e0b7763af1f8443ae62e/Brass/F%20Horn/sus/MOHorn_sus_D2_v2_1.wav) | film |
| [`Brass/F Horn/sus/MOHorn_sus_F2_v2_1.wav`](https://github.com/sgossner/VSCO-2-CE/blob/440300901dfe9275fd84e0b7763af1f8443ae62e/Brass/F%20Horn/sus/MOHorn_sus_F2_v2_1.wav) | film |
| [`Brass/F Horn/sus/MOHorn_sus_G1_v2_1.wav`](https://github.com/sgossner/VSCO-2-CE/blob/440300901dfe9275fd84e0b7763af1f8443ae62e/Brass/F%20Horn/sus/MOHorn_sus_G1_v2_1.wav) | film |
| [`Keys/Upright Nr1/UR1_C2_pp_RR1.wav`](https://github.com/sgossner/VSCO-2-CE/blob/440300901dfe9275fd84e0b7763af1f8443ae62e/Keys/Upright%20Nr1/UR1_C2_pp_RR1.wav) | film |
| [`Percussion/Anvil_Hit1_v1_Sum.wav`](https://github.com/sgossner/VSCO-2-CE/blob/440300901dfe9275fd84e0b7763af1f8443ae62e/Percussion/Anvil_Hit1_v1_Sum.wav) | title + film |
| [`Percussion/BDrumNewhit_v2_rr1_Sum.wav`](https://github.com/sgossner/VSCO-2-CE/blob/440300901dfe9275fd84e0b7763af1f8443ae62e/Percussion/BDrumNewhit_v2_rr1_Sum.wav) | film |
| [`Percussion/BDrumNewhit_v4_rr1_Sum.wav`](https://github.com/sgossner/VSCO-2-CE/blob/440300901dfe9275fd84e0b7763af1f8443ae62e/Percussion/BDrumNewhit_v4_rr1_Sum.wav) | film |
| [`Percussion/Timpani/Rolls/Timpani2_Roll_v3_rr1_Sum.wav`](https://github.com/sgossner/VSCO-2-CE/blob/440300901dfe9275fd84e0b7763af1f8443ae62e/Percussion/Timpani/Rolls/Timpani2_Roll_v3_rr1_Sum.wav) | film |
| [`Percussion/Triangle6-Hit_v1_rr1_Sum.wav`](https://github.com/sgossner/VSCO-2-CE/blob/440300901dfe9275fd84e0b7763af1f8443ae62e/Percussion/Triangle6-Hit_v1_rr1_Sum.wav) | film |
| [`Percussion/cymbal-crash1_pp_rr1.wav`](https://github.com/sgossner/VSCO-2-CE/blob/440300901dfe9275fd84e0b7763af1f8443ae62e/Percussion/cymbal-crash1_pp_rr1.wav) | film |
| [`Percussion/susCymb1-hit-bell_pp.wav`](https://github.com/sgossner/VSCO-2-CE/blob/440300901dfe9275fd84e0b7763af1f8443ae62e/Percussion/susCymb1-hit-bell_pp.wav) | film |
| [`Percussion/susCymb1-hit_pp_rr1.wav`](https://github.com/sgossner/VSCO-2-CE/blob/440300901dfe9275fd84e0b7763af1f8443ae62e/Percussion/susCymb1-hit_pp_rr1.wav) | film |
| [`Strings/Cello Section/pizzT/pizzT_B1_v1_RR1.wav`](https://github.com/sgossner/VSCO-2-CE/blob/440300901dfe9275fd84e0b7763af1f8443ae62e/Strings/Cello%20Section/pizzT/pizzT_B1_v1_RR1.wav) | film |
| [`Strings/Cello Section/pizzT/pizzT_B1_v1_RR2.wav`](https://github.com/sgossner/VSCO-2-CE/blob/440300901dfe9275fd84e0b7763af1f8443ae62e/Strings/Cello%20Section/pizzT/pizzT_B1_v1_RR2.wav) | film |
| [`Strings/Cello Section/pizzT/pizzT_C1_v1_RR1.wav`](https://github.com/sgossner/VSCO-2-CE/blob/440300901dfe9275fd84e0b7763af1f8443ae62e/Strings/Cello%20Section/pizzT/pizzT_C1_v1_RR1.wav) | film |
| [`Strings/Cello Section/pizzT/pizzT_C1_v1_RR2.wav`](https://github.com/sgossner/VSCO-2-CE/blob/440300901dfe9275fd84e0b7763af1f8443ae62e/Strings/Cello%20Section/pizzT/pizzT_C1_v1_RR2.wav) | film |
| [`Strings/Cello Section/pizzT/pizzT_D2_v1_RR1.wav`](https://github.com/sgossner/VSCO-2-CE/blob/440300901dfe9275fd84e0b7763af1f8443ae62e/Strings/Cello%20Section/pizzT/pizzT_D2_v1_RR1.wav) | film |
| [`Strings/Cello Section/pizzT/pizzT_D2_v1_RR2.wav`](https://github.com/sgossner/VSCO-2-CE/blob/440300901dfe9275fd84e0b7763af1f8443ae62e/Strings/Cello%20Section/pizzT/pizzT_D2_v1_RR2.wav) | film |
| [`Strings/Cello Section/pizzT/pizzT_E1_v1_RR1.wav`](https://github.com/sgossner/VSCO-2-CE/blob/440300901dfe9275fd84e0b7763af1f8443ae62e/Strings/Cello%20Section/pizzT/pizzT_E1_v1_RR1.wav) | title + film |
| [`Strings/Cello Section/pizzT/pizzT_E1_v1_RR2.wav`](https://github.com/sgossner/VSCO-2-CE/blob/440300901dfe9275fd84e0b7763af1f8443ae62e/Strings/Cello%20Section/pizzT/pizzT_E1_v1_RR2.wav) | film |
| [`Strings/Cello Section/pizzT/pizzT_F2_v1_RR1.wav`](https://github.com/sgossner/VSCO-2-CE/blob/440300901dfe9275fd84e0b7763af1f8443ae62e/Strings/Cello%20Section/pizzT/pizzT_F2_v1_RR1.wav) | film |
| [`Strings/Cello Section/pizzT/pizzT_G1_v1_RR1.wav`](https://github.com/sgossner/VSCO-2-CE/blob/440300901dfe9275fd84e0b7763af1f8443ae62e/Strings/Cello%20Section/pizzT/pizzT_G1_v1_RR1.wav) | title + film |
| [`Strings/Cello Section/pizzT/pizzT_G1_v1_RR2.wav`](https://github.com/sgossner/VSCO-2-CE/blob/440300901dfe9275fd84e0b7763af1f8443ae62e/Strings/Cello%20Section/pizzT/pizzT_G1_v1_RR2.wav) | film |
| [`Strings/Cello Section/spic/spic_B1_v1_RR1.wav`](https://github.com/sgossner/VSCO-2-CE/blob/440300901dfe9275fd84e0b7763af1f8443ae62e/Strings/Cello%20Section/spic/spic_B1_v1_RR1.wav) | title + film |
| [`Strings/Cello Section/spic/spic_B1_v1_RR2.wav`](https://github.com/sgossner/VSCO-2-CE/blob/440300901dfe9275fd84e0b7763af1f8443ae62e/Strings/Cello%20Section/spic/spic_B1_v1_RR2.wav) | film |
| [`Strings/Cello Section/spic/spic_D2_v1_RR1.wav`](https://github.com/sgossner/VSCO-2-CE/blob/440300901dfe9275fd84e0b7763af1f8443ae62e/Strings/Cello%20Section/spic/spic_D2_v1_RR1.wav) | film |
| [`Strings/Cello Section/spic/spic_D2_v1_RR2.wav`](https://github.com/sgossner/VSCO-2-CE/blob/440300901dfe9275fd84e0b7763af1f8443ae62e/Strings/Cello%20Section/spic/spic_D2_v1_RR2.wav) | film |
| [`Strings/Cello Section/spic/spic_E1_v1_RR1.wav`](https://github.com/sgossner/VSCO-2-CE/blob/440300901dfe9275fd84e0b7763af1f8443ae62e/Strings/Cello%20Section/spic/spic_E1_v1_RR1.wav) | film |
| [`Strings/Cello Section/spic/spic_E1_v1_RR2.wav`](https://github.com/sgossner/VSCO-2-CE/blob/440300901dfe9275fd84e0b7763af1f8443ae62e/Strings/Cello%20Section/spic/spic_E1_v1_RR2.wav) | film |
| [`Strings/Cello Section/spic/spic_F2_v1_RR1.wav`](https://github.com/sgossner/VSCO-2-CE/blob/440300901dfe9275fd84e0b7763af1f8443ae62e/Strings/Cello%20Section/spic/spic_F2_v1_RR1.wav) | film |
| [`Strings/Cello Section/spic/spic_G1_v1_RR1.wav`](https://github.com/sgossner/VSCO-2-CE/blob/440300901dfe9275fd84e0b7763af1f8443ae62e/Strings/Cello%20Section/spic/spic_G1_v1_RR1.wav) | film |
| [`Strings/Cello Section/spic/spic_G1_v1_RR2.wav`](https://github.com/sgossner/VSCO-2-CE/blob/440300901dfe9275fd84e0b7763af1f8443ae62e/Strings/Cello%20Section/spic/spic_G1_v1_RR2.wav) | film |
| [`Strings/Cello Section/susvib/susvib_B1_v1_1.wav`](https://github.com/sgossner/VSCO-2-CE/blob/440300901dfe9275fd84e0b7763af1f8443ae62e/Strings/Cello%20Section/susvib/susvib_B1_v1_1.wav) | title + film |
| [`Strings/Cello Section/susvib/susvib_C3_v1_1.wav`](https://github.com/sgossner/VSCO-2-CE/blob/440300901dfe9275fd84e0b7763af1f8443ae62e/Strings/Cello%20Section/susvib/susvib_C3_v1_1.wav) | film |
| [`Strings/Cello Section/susvib/susvib_D2_v1_1.wav`](https://github.com/sgossner/VSCO-2-CE/blob/440300901dfe9275fd84e0b7763af1f8443ae62e/Strings/Cello%20Section/susvib/susvib_D2_v1_1.wav) | title + film |
| [`Strings/Cello Section/susvib/susvib_E1_v1_1.wav`](https://github.com/sgossner/VSCO-2-CE/blob/440300901dfe9275fd84e0b7763af1f8443ae62e/Strings/Cello%20Section/susvib/susvib_E1_v1_1.wav) | film |
| [`Strings/Cello Section/susvib/susvib_G1_v1_1.wav`](https://github.com/sgossner/VSCO-2-CE/blob/440300901dfe9275fd84e0b7763af1f8443ae62e/Strings/Cello%20Section/susvib/susvib_G1_v1_1.wav) | film |
| [`Strings/Cello Section/trem/trem_B1_v1_1.wav`](https://github.com/sgossner/VSCO-2-CE/blob/440300901dfe9275fd84e0b7763af1f8443ae62e/Strings/Cello%20Section/trem/trem_B1_v1_1.wav) | film |
| [`Strings/Cello Section/trem/trem_E1_v1_1.wav`](https://github.com/sgossner/VSCO-2-CE/blob/440300901dfe9275fd84e0b7763af1f8443ae62e/Strings/Cello%20Section/trem/trem_E1_v1_1.wav) | film |
| [`Strings/Harp/KSHarp_A2_mf.wav`](https://github.com/sgossner/VSCO-2-CE/blob/440300901dfe9275fd84e0b7763af1f8443ae62e/Strings/Harp/KSHarp_A2_mf.wav) | title + film |
| [`Strings/Harp/KSHarp_A4_mf.wav`](https://github.com/sgossner/VSCO-2-CE/blob/440300901dfe9275fd84e0b7763af1f8443ae62e/Strings/Harp/KSHarp_A4_mf.wav) | title + film |
| [`Strings/Harp/KSHarp_B3_mf.wav`](https://github.com/sgossner/VSCO-2-CE/blob/440300901dfe9275fd84e0b7763af1f8443ae62e/Strings/Harp/KSHarp_B3_mf.wav) | film |
| [`Strings/Harp/KSHarp_B5_mf.wav`](https://github.com/sgossner/VSCO-2-CE/blob/440300901dfe9275fd84e0b7763af1f8443ae62e/Strings/Harp/KSHarp_B5_mf.wav) | film |
| [`Strings/Harp/KSHarp_C3_mf.wav`](https://github.com/sgossner/VSCO-2-CE/blob/440300901dfe9275fd84e0b7763af1f8443ae62e/Strings/Harp/KSHarp_C3_mf.wav) | title + film |
| [`Strings/Harp/KSHarp_C5_mf.wav`](https://github.com/sgossner/VSCO-2-CE/blob/440300901dfe9275fd84e0b7763af1f8443ae62e/Strings/Harp/KSHarp_C5_mf.wav) | film |
| [`Strings/Harp/KSHarp_D2_mf.wav`](https://github.com/sgossner/VSCO-2-CE/blob/440300901dfe9275fd84e0b7763af1f8443ae62e/Strings/Harp/KSHarp_D2_mf.wav) | film |
| [`Strings/Harp/KSHarp_D4_mf.wav`](https://github.com/sgossner/VSCO-2-CE/blob/440300901dfe9275fd84e0b7763af1f8443ae62e/Strings/Harp/KSHarp_D4_mf.wav) | title + film |
| [`Strings/Harp/KSHarp_E3_mf.wav`](https://github.com/sgossner/VSCO-2-CE/blob/440300901dfe9275fd84e0b7763af1f8443ae62e/Strings/Harp/KSHarp_E3_mf.wav) | title + film |
| [`Strings/Harp/KSHarp_E5_mf.wav`](https://github.com/sgossner/VSCO-2-CE/blob/440300901dfe9275fd84e0b7763af1f8443ae62e/Strings/Harp/KSHarp_E5_mf.wav) | title + film |
| [`Strings/Harp/KSHarp_F4_mf.wav`](https://github.com/sgossner/VSCO-2-CE/blob/440300901dfe9275fd84e0b7763af1f8443ae62e/Strings/Harp/KSHarp_F4_mf.wav) | title + film |
| [`Strings/Harp/KSHarp_G3_mf.wav`](https://github.com/sgossner/VSCO-2-CE/blob/440300901dfe9275fd84e0b7763af1f8443ae62e/Strings/Harp/KSHarp_G3_mf.wav) | title + film |
| [`Strings/Harp/KSHarp_G5_mf.wav`](https://github.com/sgossner/VSCO-2-CE/blob/440300901dfe9275fd84e0b7763af1f8443ae62e/Strings/Harp/KSHarp_G5_mf.wav) | film |
| [`Strings/Solo Contrabass/Pizz/BKCtbss_Pizz_A#0_v1_rr1.wav`](https://github.com/sgossner/VSCO-2-CE/blob/440300901dfe9275fd84e0b7763af1f8443ae62e/Strings/Solo%20Contrabass/Pizz/BKCtbss_Pizz_A%230_v1_rr1.wav) | title + film |
| [`Strings/Solo Contrabass/Pizz/BKCtbss_Pizz_A#0_v1_rr2.wav`](https://github.com/sgossner/VSCO-2-CE/blob/440300901dfe9275fd84e0b7763af1f8443ae62e/Strings/Solo%20Contrabass/Pizz/BKCtbss_Pizz_A%230_v1_rr2.wav) | film |
| [`Strings/Solo Contrabass/Pizz/BKCtbss_Pizz_C1_v1_rr1.wav`](https://github.com/sgossner/VSCO-2-CE/blob/440300901dfe9275fd84e0b7763af1f8443ae62e/Strings/Solo%20Contrabass/Pizz/BKCtbss_Pizz_C1_v1_rr1.wav) | film |
| [`Strings/Solo Contrabass/Pizz/BKCtbss_Pizz_C1_v1_rr2.wav`](https://github.com/sgossner/VSCO-2-CE/blob/440300901dfe9275fd84e0b7763af1f8443ae62e/Strings/Solo%20Contrabass/Pizz/BKCtbss_Pizz_C1_v1_rr2.wav) | film |
| [`Strings/Solo Contrabass/Pizz/BKCtbss_Pizz_D1_v1_rr1.wav`](https://github.com/sgossner/VSCO-2-CE/blob/440300901dfe9275fd84e0b7763af1f8443ae62e/Strings/Solo%20Contrabass/Pizz/BKCtbss_Pizz_D1_v1_rr1.wav) | film |
| [`Strings/Solo Contrabass/Pizz/BKCtbss_Pizz_D1_v1_rr2.wav`](https://github.com/sgossner/VSCO-2-CE/blob/440300901dfe9275fd84e0b7763af1f8443ae62e/Strings/Solo%20Contrabass/Pizz/BKCtbss_Pizz_D1_v1_rr2.wav) | film |
| [`Strings/Solo Contrabass/Pizz/BKCtbss_Pizz_E0_v1_rr1.wav`](https://github.com/sgossner/VSCO-2-CE/blob/440300901dfe9275fd84e0b7763af1f8443ae62e/Strings/Solo%20Contrabass/Pizz/BKCtbss_Pizz_E0_v1_rr1.wav) | film |
| [`Strings/Solo Contrabass/Pizz/BKCtbss_Pizz_E1_v1_rr1.wav`](https://github.com/sgossner/VSCO-2-CE/blob/440300901dfe9275fd84e0b7763af1f8443ae62e/Strings/Solo%20Contrabass/Pizz/BKCtbss_Pizz_E1_v1_rr1.wav) | film |
| [`Strings/Solo Contrabass/Pizz/BKCtbss_Pizz_F#0_v1_rr1.wav`](https://github.com/sgossner/VSCO-2-CE/blob/440300901dfe9275fd84e0b7763af1f8443ae62e/Strings/Solo%20Contrabass/Pizz/BKCtbss_Pizz_F%230_v1_rr1.wav) | film |
| [`Strings/Solo Contrabass/Pizz/BKCtbss_Pizz_F#1_v1_rr1.wav`](https://github.com/sgossner/VSCO-2-CE/blob/440300901dfe9275fd84e0b7763af1f8443ae62e/Strings/Solo%20Contrabass/Pizz/BKCtbss_Pizz_F%231_v1_rr1.wav) | film |
| [`Strings/Solo Contrabass/Pizz/BKCtbss_Pizz_F#1_v1_rr2.wav`](https://github.com/sgossner/VSCO-2-CE/blob/440300901dfe9275fd84e0b7763af1f8443ae62e/Strings/Solo%20Contrabass/Pizz/BKCtbss_Pizz_F%231_v1_rr2.wav) | film |
| [`Strings/Solo Contrabass/Pizz/BKCtbss_Pizz_G0_v1_rr1.wav`](https://github.com/sgossner/VSCO-2-CE/blob/440300901dfe9275fd84e0b7763af1f8443ae62e/Strings/Solo%20Contrabass/Pizz/BKCtbss_Pizz_G0_v1_rr1.wav) | film |
| [`Strings/Solo Contrabass/Pizz/BKCtbss_Pizz_G0_v1_rr2.wav`](https://github.com/sgossner/VSCO-2-CE/blob/440300901dfe9275fd84e0b7763af1f8443ae62e/Strings/Solo%20Contrabass/Pizz/BKCtbss_Pizz_G0_v1_rr2.wav) | film |
| [`Strings/Solo Contrabass/SusVib/BKCtbss_SusVib_A#0_v1_rr1.wav`](https://github.com/sgossner/VSCO-2-CE/blob/440300901dfe9275fd84e0b7763af1f8443ae62e/Strings/Solo%20Contrabass/SusVib/BKCtbss_SusVib_A%230_v1_rr1.wav) | film |
| [`Strings/Solo Contrabass/SusVib/BKCtbss_SusVib_C1_v1_rr1.wav`](https://github.com/sgossner/VSCO-2-CE/blob/440300901dfe9275fd84e0b7763af1f8443ae62e/Strings/Solo%20Contrabass/SusVib/BKCtbss_SusVib_C1_v1_rr1.wav) | film |
| [`Strings/Solo Contrabass/SusVib/BKCtbss_SusVib_D1_v1_rr1.wav`](https://github.com/sgossner/VSCO-2-CE/blob/440300901dfe9275fd84e0b7763af1f8443ae62e/Strings/Solo%20Contrabass/SusVib/BKCtbss_SusVib_D1_v1_rr1.wav) | film |
| [`Strings/Solo Contrabass/SusVib/BKCtbss_SusVib_E1_v1_rr1.wav`](https://github.com/sgossner/VSCO-2-CE/blob/440300901dfe9275fd84e0b7763af1f8443ae62e/Strings/Solo%20Contrabass/SusVib/BKCtbss_SusVib_E1_v1_rr1.wav) | film |
| [`Strings/Solo Contrabass/SusVib/BKCtbss_SusVib_G0_v1_rr1.wav`](https://github.com/sgossner/VSCO-2-CE/blob/440300901dfe9275fd84e0b7763af1f8443ae62e/Strings/Solo%20Contrabass/SusVib/BKCtbss_SusVib_G0_v1_rr1.wav) | film |
| [`Strings/Solo Violin/Arco Vib/LLVln_ArcoVib_A4_p.wav`](https://github.com/sgossner/VSCO-2-CE/blob/440300901dfe9275fd84e0b7763af1f8443ae62e/Strings/Solo%20Violin/Arco%20Vib/LLVln_ArcoVib_A4_p.wav) | film |
| [`Strings/Solo Violin/Arco Vib/LLVln_ArcoVib_C4_p.wav`](https://github.com/sgossner/VSCO-2-CE/blob/440300901dfe9275fd84e0b7763af1f8443ae62e/Strings/Solo%20Violin/Arco%20Vib/LLVln_ArcoVib_C4_p.wav) | title |
| [`Strings/Solo Violin/Arco Vib/LLVln_ArcoVib_C5_p.wav`](https://github.com/sgossner/VSCO-2-CE/blob/440300901dfe9275fd84e0b7763af1f8443ae62e/Strings/Solo%20Violin/Arco%20Vib/LLVln_ArcoVib_C5_p.wav) | film |
| [`Strings/Solo Violin/Arco Vib/LLVln_ArcoVib_E5_p.wav`](https://github.com/sgossner/VSCO-2-CE/blob/440300901dfe9275fd84e0b7763af1f8443ae62e/Strings/Solo%20Violin/Arco%20Vib/LLVln_ArcoVib_E5_p.wav) | film |
| [`Strings/Viola Section/pizz/ViolaEns_pizz_B2_v1_rr1.wav`](https://github.com/sgossner/VSCO-2-CE/blob/440300901dfe9275fd84e0b7763af1f8443ae62e/Strings/Viola%20Section/pizz/ViolaEns_pizz_B2_v1_rr1.wav) | title + film |
| [`Strings/Viola Section/pizz/ViolaEns_pizz_B2_v1_rr2.wav`](https://github.com/sgossner/VSCO-2-CE/blob/440300901dfe9275fd84e0b7763af1f8443ae62e/Strings/Viola%20Section/pizz/ViolaEns_pizz_B2_v1_rr2.wav) | film |
| [`Strings/Viola Section/pizz/ViolaEns_pizz_C2_v1_rr1.wav`](https://github.com/sgossner/VSCO-2-CE/blob/440300901dfe9275fd84e0b7763af1f8443ae62e/Strings/Viola%20Section/pizz/ViolaEns_pizz_C2_v1_rr1.wav) | film |
| [`Strings/Viola Section/pizz/ViolaEns_pizz_C2_v1_rr2.wav`](https://github.com/sgossner/VSCO-2-CE/blob/440300901dfe9275fd84e0b7763af1f8443ae62e/Strings/Viola%20Section/pizz/ViolaEns_pizz_C2_v1_rr2.wav) | film |
| [`Strings/Viola Section/pizz/ViolaEns_pizz_D3_v1_rr1.wav`](https://github.com/sgossner/VSCO-2-CE/blob/440300901dfe9275fd84e0b7763af1f8443ae62e/Strings/Viola%20Section/pizz/ViolaEns_pizz_D3_v1_rr1.wav) | film |
| [`Strings/Viola Section/pizz/ViolaEns_pizz_E2_v1_rr1.wav`](https://github.com/sgossner/VSCO-2-CE/blob/440300901dfe9275fd84e0b7763af1f8443ae62e/Strings/Viola%20Section/pizz/ViolaEns_pizz_E2_v1_rr1.wav) | film |
| [`Strings/Viola Section/pizz/ViolaEns_pizz_E2_v1_rr2.wav`](https://github.com/sgossner/VSCO-2-CE/blob/440300901dfe9275fd84e0b7763af1f8443ae62e/Strings/Viola%20Section/pizz/ViolaEns_pizz_E2_v1_rr2.wav) | film |
| [`Strings/Viola Section/pizz/ViolaEns_pizz_F3_v1_rr1.wav`](https://github.com/sgossner/VSCO-2-CE/blob/440300901dfe9275fd84e0b7763af1f8443ae62e/Strings/Viola%20Section/pizz/ViolaEns_pizz_F3_v1_rr1.wav) | film |
| [`Strings/Viola Section/pizz/ViolaEns_pizz_G2_v1_rr1.wav`](https://github.com/sgossner/VSCO-2-CE/blob/440300901dfe9275fd84e0b7763af1f8443ae62e/Strings/Viola%20Section/pizz/ViolaEns_pizz_G2_v1_rr1.wav) | film |
| [`Strings/Viola Section/pizz/ViolaEns_pizz_G2_v1_rr2.wav`](https://github.com/sgossner/VSCO-2-CE/blob/440300901dfe9275fd84e0b7763af1f8443ae62e/Strings/Viola%20Section/pizz/ViolaEns_pizz_G2_v1_rr2.wav) | film |
| [`Strings/Viola Section/spic/Violas_spic_B2_v1_rr1.wav`](https://github.com/sgossner/VSCO-2-CE/blob/440300901dfe9275fd84e0b7763af1f8443ae62e/Strings/Viola%20Section/spic/Violas_spic_B2_v1_rr1.wav) | film |
| [`Strings/Viola Section/spic/Violas_spic_B2_v1_rr2.wav`](https://github.com/sgossner/VSCO-2-CE/blob/440300901dfe9275fd84e0b7763af1f8443ae62e/Strings/Viola%20Section/spic/Violas_spic_B2_v1_rr2.wav) | film |
| [`Strings/Viola Section/spic/Violas_spic_C2_v1_rr1.wav`](https://github.com/sgossner/VSCO-2-CE/blob/440300901dfe9275fd84e0b7763af1f8443ae62e/Strings/Viola%20Section/spic/Violas_spic_C2_v1_rr1.wav) | film |
| [`Strings/Viola Section/spic/Violas_spic_C2_v1_rr2.wav`](https://github.com/sgossner/VSCO-2-CE/blob/440300901dfe9275fd84e0b7763af1f8443ae62e/Strings/Viola%20Section/spic/Violas_spic_C2_v1_rr2.wav) | film |
| [`Strings/Viola Section/spic/Violas_spic_D3_v1_rr1.wav`](https://github.com/sgossner/VSCO-2-CE/blob/440300901dfe9275fd84e0b7763af1f8443ae62e/Strings/Viola%20Section/spic/Violas_spic_D3_v1_rr1.wav) | film |
| [`Strings/Viola Section/spic/Violas_spic_D3_v1_rr2.wav`](https://github.com/sgossner/VSCO-2-CE/blob/440300901dfe9275fd84e0b7763af1f8443ae62e/Strings/Viola%20Section/spic/Violas_spic_D3_v1_rr2.wav) | film |
| [`Strings/Viola Section/spic/Violas_spic_E2_v1_rr1.wav`](https://github.com/sgossner/VSCO-2-CE/blob/440300901dfe9275fd84e0b7763af1f8443ae62e/Strings/Viola%20Section/spic/Violas_spic_E2_v1_rr1.wav) | film |
| [`Strings/Viola Section/spic/Violas_spic_E2_v1_rr2.wav`](https://github.com/sgossner/VSCO-2-CE/blob/440300901dfe9275fd84e0b7763af1f8443ae62e/Strings/Viola%20Section/spic/Violas_spic_E2_v1_rr2.wav) | film |
| [`Strings/Viola Section/spic/Violas_spic_F3_v1_rr1.wav`](https://github.com/sgossner/VSCO-2-CE/blob/440300901dfe9275fd84e0b7763af1f8443ae62e/Strings/Viola%20Section/spic/Violas_spic_F3_v1_rr1.wav) | film |
| [`Strings/Viola Section/spic/Violas_spic_F3_v1_rr2.wav`](https://github.com/sgossner/VSCO-2-CE/blob/440300901dfe9275fd84e0b7763af1f8443ae62e/Strings/Viola%20Section/spic/Violas_spic_F3_v1_rr2.wav) | film |
| [`Strings/Viola Section/spic/Violas_spic_G2_v1_rr1.wav`](https://github.com/sgossner/VSCO-2-CE/blob/440300901dfe9275fd84e0b7763af1f8443ae62e/Strings/Viola%20Section/spic/Violas_spic_G2_v1_rr1.wav) | film |
| [`Strings/Viola Section/spic/Violas_spic_G2_v1_rr2.wav`](https://github.com/sgossner/VSCO-2-CE/blob/440300901dfe9275fd84e0b7763af1f8443ae62e/Strings/Viola%20Section/spic/Violas_spic_G2_v1_rr2.wav) | film |
| [`Strings/Viola Section/susvib/ViolaEns_susvib_B2_v1_1.wav`](https://github.com/sgossner/VSCO-2-CE/blob/440300901dfe9275fd84e0b7763af1f8443ae62e/Strings/Viola%20Section/susvib/ViolaEns_susvib_B2_v1_1.wav) | film |
| [`Strings/Viola Section/susvib/ViolaEns_susvib_D2_v1_1.wav`](https://github.com/sgossner/VSCO-2-CE/blob/440300901dfe9275fd84e0b7763af1f8443ae62e/Strings/Viola%20Section/susvib/ViolaEns_susvib_D2_v1_1.wav) | film |
| [`Strings/Viola Section/susvib/ViolaEns_susvib_E2_v1_1.wav`](https://github.com/sgossner/VSCO-2-CE/blob/440300901dfe9275fd84e0b7763af1f8443ae62e/Strings/Viola%20Section/susvib/ViolaEns_susvib_E2_v1_1.wav) | film |
| [`Strings/Viola Section/susvib/ViolaEns_susvib_G2_v1_1.wav`](https://github.com/sgossner/VSCO-2-CE/blob/440300901dfe9275fd84e0b7763af1f8443ae62e/Strings/Viola%20Section/susvib/ViolaEns_susvib_G2_v1_1.wav) | title + film |
| [`Strings/Violin Section/Pizz/VlnEns_Pizz_A2_v1_rr1.wav`](https://github.com/sgossner/VSCO-2-CE/blob/440300901dfe9275fd84e0b7763af1f8443ae62e/Strings/Violin%20Section/Pizz/VlnEns_Pizz_A2_v1_rr1.wav) | film |
| [`Strings/Violin Section/Pizz/VlnEns_Pizz_A3_v1_rr1.wav`](https://github.com/sgossner/VSCO-2-CE/blob/440300901dfe9275fd84e0b7763af1f8443ae62e/Strings/Violin%20Section/Pizz/VlnEns_Pizz_A3_v1_rr1.wav) | title + film |
| [`Strings/Violin Section/Pizz/VlnEns_Pizz_A3_v1_rr2.wav`](https://github.com/sgossner/VSCO-2-CE/blob/440300901dfe9275fd84e0b7763af1f8443ae62e/Strings/Violin%20Section/Pizz/VlnEns_Pizz_A3_v1_rr2.wav) | film |
| [`Strings/Violin Section/Pizz/VlnEns_Pizz_B2_v1_rr1.wav`](https://github.com/sgossner/VSCO-2-CE/blob/440300901dfe9275fd84e0b7763af1f8443ae62e/Strings/Violin%20Section/Pizz/VlnEns_Pizz_B2_v1_rr1.wav) | film |
| [`Strings/Violin Section/Pizz/VlnEns_Pizz_C4_v1_rr1.wav`](https://github.com/sgossner/VSCO-2-CE/blob/440300901dfe9275fd84e0b7763af1f8443ae62e/Strings/Violin%20Section/Pizz/VlnEns_Pizz_C4_v1_rr1.wav) | film |
| [`Strings/Violin Section/Pizz/VlnEns_Pizz_C4_v1_rr2.wav`](https://github.com/sgossner/VSCO-2-CE/blob/440300901dfe9275fd84e0b7763af1f8443ae62e/Strings/Violin%20Section/Pizz/VlnEns_Pizz_C4_v1_rr2.wav) | film |
| [`Strings/Violin Section/Pizz/VlnEns_Pizz_D3_v1_rr1.wav`](https://github.com/sgossner/VSCO-2-CE/blob/440300901dfe9275fd84e0b7763af1f8443ae62e/Strings/Violin%20Section/Pizz/VlnEns_Pizz_D3_v1_rr1.wav) | film |
| [`Strings/Violin Section/Pizz/VlnEns_Pizz_D3_v1_rr2.wav`](https://github.com/sgossner/VSCO-2-CE/blob/440300901dfe9275fd84e0b7763af1f8443ae62e/Strings/Violin%20Section/Pizz/VlnEns_Pizz_D3_v1_rr2.wav) | film |
| [`Strings/Violin Section/Pizz/VlnEns_Pizz_E4_v1_rr1.wav`](https://github.com/sgossner/VSCO-2-CE/blob/440300901dfe9275fd84e0b7763af1f8443ae62e/Strings/Violin%20Section/Pizz/VlnEns_Pizz_E4_v1_rr1.wav) | title |
| [`Strings/Violin Section/Pizz/VlnEns_Pizz_F#3_v1_rr1.wav`](https://github.com/sgossner/VSCO-2-CE/blob/440300901dfe9275fd84e0b7763af1f8443ae62e/Strings/Violin%20Section/Pizz/VlnEns_Pizz_F%233_v1_rr1.wav) | film |
| [`Strings/Violin Section/Pizz/VlnEns_Pizz_F#3_v1_rr2.wav`](https://github.com/sgossner/VSCO-2-CE/blob/440300901dfe9275fd84e0b7763af1f8443ae62e/Strings/Violin%20Section/Pizz/VlnEns_Pizz_F%233_v1_rr2.wav) | film |
| [`Strings/Violin Section/Spic/VlnEns_Spic_A2_v2_rr1.wav`](https://github.com/sgossner/VSCO-2-CE/blob/440300901dfe9275fd84e0b7763af1f8443ae62e/Strings/Violin%20Section/Spic/VlnEns_Spic_A2_v2_rr1.wav) | film |
| [`Strings/Violin Section/Spic/VlnEns_Spic_A2_v2_rr2.wav`](https://github.com/sgossner/VSCO-2-CE/blob/440300901dfe9275fd84e0b7763af1f8443ae62e/Strings/Violin%20Section/Spic/VlnEns_Spic_A2_v2_rr2.wav) | film |
| [`Strings/Violin Section/Spic/VlnEns_Spic_A3_v2_rr1.wav`](https://github.com/sgossner/VSCO-2-CE/blob/440300901dfe9275fd84e0b7763af1f8443ae62e/Strings/Violin%20Section/Spic/VlnEns_Spic_A3_v2_rr1.wav) | film |
| [`Strings/Violin Section/Spic/VlnEns_Spic_A3_v2_rr2.wav`](https://github.com/sgossner/VSCO-2-CE/blob/440300901dfe9275fd84e0b7763af1f8443ae62e/Strings/Violin%20Section/Spic/VlnEns_Spic_A3_v2_rr2.wav) | film |
| [`Strings/Violin Section/Spic/VlnEns_Spic_B2_v2_rr1.wav`](https://github.com/sgossner/VSCO-2-CE/blob/440300901dfe9275fd84e0b7763af1f8443ae62e/Strings/Violin%20Section/Spic/VlnEns_Spic_B2_v2_rr1.wav) | film |
| [`Strings/Violin Section/Spic/VlnEns_Spic_C4_v2_rr1.wav`](https://github.com/sgossner/VSCO-2-CE/blob/440300901dfe9275fd84e0b7763af1f8443ae62e/Strings/Violin%20Section/Spic/VlnEns_Spic_C4_v2_rr1.wav) | film |
| [`Strings/Violin Section/Spic/VlnEns_Spic_C4_v2_rr2.wav`](https://github.com/sgossner/VSCO-2-CE/blob/440300901dfe9275fd84e0b7763af1f8443ae62e/Strings/Violin%20Section/Spic/VlnEns_Spic_C4_v2_rr2.wav) | film |
| [`Strings/Violin Section/Spic/VlnEns_Spic_D3_v2_rr1.wav`](https://github.com/sgossner/VSCO-2-CE/blob/440300901dfe9275fd84e0b7763af1f8443ae62e/Strings/Violin%20Section/Spic/VlnEns_Spic_D3_v2_rr1.wav) | film |
| [`Strings/Violin Section/Spic/VlnEns_Spic_D3_v2_rr2.wav`](https://github.com/sgossner/VSCO-2-CE/blob/440300901dfe9275fd84e0b7763af1f8443ae62e/Strings/Violin%20Section/Spic/VlnEns_Spic_D3_v2_rr2.wav) | film |
| [`Strings/Violin Section/Spic/VlnEns_Spic_E4_v2_rr1.wav`](https://github.com/sgossner/VSCO-2-CE/blob/440300901dfe9275fd84e0b7763af1f8443ae62e/Strings/Violin%20Section/Spic/VlnEns_Spic_E4_v2_rr1.wav) | film |
| [`Strings/Violin Section/Spic/VlnEns_Spic_E4_v2_rr2.wav`](https://github.com/sgossner/VSCO-2-CE/blob/440300901dfe9275fd84e0b7763af1f8443ae62e/Strings/Violin%20Section/Spic/VlnEns_Spic_E4_v2_rr2.wav) | film |
| [`Strings/Violin Section/Spic/VlnEns_Spic_F#3_v2_rr1.wav`](https://github.com/sgossner/VSCO-2-CE/blob/440300901dfe9275fd84e0b7763af1f8443ae62e/Strings/Violin%20Section/Spic/VlnEns_Spic_F%233_v2_rr1.wav) | film |
| [`Strings/Violin Section/Spic/VlnEns_Spic_F#3_v2_rr2.wav`](https://github.com/sgossner/VSCO-2-CE/blob/440300901dfe9275fd84e0b7763af1f8443ae62e/Strings/Violin%20Section/Spic/VlnEns_Spic_F%233_v2_rr2.wav) | film |
| [`Strings/Violin Section/Trem/VlnEns_Trem_A3_v1.wav`](https://github.com/sgossner/VSCO-2-CE/blob/440300901dfe9275fd84e0b7763af1f8443ae62e/Strings/Violin%20Section/Trem/VlnEns_Trem_A3_v1.wav) | film |
| [`Strings/Violin Section/Trem/VlnEns_Trem_C4_v1.wav`](https://github.com/sgossner/VSCO-2-CE/blob/440300901dfe9275fd84e0b7763af1f8443ae62e/Strings/Violin%20Section/Trem/VlnEns_Trem_C4_v1.wav) | film |
| [`Strings/Violin Section/susVib/VlnEns_susVib_A3_v1.wav`](https://github.com/sgossner/VSCO-2-CE/blob/440300901dfe9275fd84e0b7763af1f8443ae62e/Strings/Violin%20Section/susVib/VlnEns_susVib_A3_v1.wav) | film |
| [`Strings/Violin Section/susVib/VlnEns_susVib_B2_v1.wav`](https://github.com/sgossner/VSCO-2-CE/blob/440300901dfe9275fd84e0b7763af1f8443ae62e/Strings/Violin%20Section/susVib/VlnEns_susVib_B2_v1.wav) | film |
| [`Strings/Violin Section/susVib/VlnEns_susVib_C4_v1.wav`](https://github.com/sgossner/VSCO-2-CE/blob/440300901dfe9275fd84e0b7763af1f8443ae62e/Strings/Violin%20Section/susVib/VlnEns_susVib_C4_v1.wav) | film |
| [`Strings/Violin Section/susVib/VlnEns_susVib_D3_v1.wav`](https://github.com/sgossner/VSCO-2-CE/blob/440300901dfe9275fd84e0b7763af1f8443ae62e/Strings/Violin%20Section/susVib/VlnEns_susVib_D3_v1.wav) | film |
| [`Strings/Violin Section/susVib/VlnEns_susVib_E4_v1.wav`](https://github.com/sgossner/VSCO-2-CE/blob/440300901dfe9275fd84e0b7763af1f8443ae62e/Strings/Violin%20Section/susVib/VlnEns_susVib_E4_v1.wav) | film |
| [`Strings/Violin Section/susVib/VlnEns_susVib_F#3_v1.wav`](https://github.com/sgossner/VSCO-2-CE/blob/440300901dfe9275fd84e0b7763af1f8443ae62e/Strings/Violin%20Section/susVib/VlnEns_susVib_F%233_v1.wav) | film |
| [`Strings/Violin Section/susVib/VlnEns_susVib_G4_v1.wav`](https://github.com/sgossner/VSCO-2-CE/blob/440300901dfe9275fd84e0b7763af1f8443ae62e/Strings/Violin%20Section/susVib/VlnEns_susVib_G4_v1.wav) | film |
| [`Woodwinds/Bassoon/stac/PSBassoon_A1_v2_rr1.wav`](https://github.com/sgossner/VSCO-2-CE/blob/440300901dfe9275fd84e0b7763af1f8443ae62e/Woodwinds/Bassoon/stac/PSBassoon_A1_v2_rr1.wav) | film |
| [`Woodwinds/Bassoon/stac/PSBassoon_A1_v2_rr2.wav`](https://github.com/sgossner/VSCO-2-CE/blob/440300901dfe9275fd84e0b7763af1f8443ae62e/Woodwinds/Bassoon/stac/PSBassoon_A1_v2_rr2.wav) | film |
| [`Woodwinds/Bassoon/stac/PSBassoon_A2_v2_rr1.wav`](https://github.com/sgossner/VSCO-2-CE/blob/440300901dfe9275fd84e0b7763af1f8443ae62e/Woodwinds/Bassoon/stac/PSBassoon_A2_v2_rr1.wav) | film |
| [`Woodwinds/Bassoon/stac/PSBassoon_C2_v2_rr1.wav`](https://github.com/sgossner/VSCO-2-CE/blob/440300901dfe9275fd84e0b7763af1f8443ae62e/Woodwinds/Bassoon/stac/PSBassoon_C2_v2_rr1.wav) | title + film |
| [`Woodwinds/Bassoon/stac/PSBassoon_C2_v2_rr2.wav`](https://github.com/sgossner/VSCO-2-CE/blob/440300901dfe9275fd84e0b7763af1f8443ae62e/Woodwinds/Bassoon/stac/PSBassoon_C2_v2_rr2.wav) | film |
| [`Woodwinds/Bassoon/stac/PSBassoon_D#2_v2_rr1.wav`](https://github.com/sgossner/VSCO-2-CE/blob/440300901dfe9275fd84e0b7763af1f8443ae62e/Woodwinds/Bassoon/stac/PSBassoon_D%232_v2_rr1.wav) | film |
| [`Woodwinds/Bassoon/stac/PSBassoon_D#2_v2_rr2.wav`](https://github.com/sgossner/VSCO-2-CE/blob/440300901dfe9275fd84e0b7763af1f8443ae62e/Woodwinds/Bassoon/stac/PSBassoon_D%232_v2_rr2.wav) | film |
| [`Woodwinds/Bassoon/stac/PSBassoon_D1_v2_rr1.wav`](https://github.com/sgossner/VSCO-2-CE/blob/440300901dfe9275fd84e0b7763af1f8443ae62e/Woodwinds/Bassoon/stac/PSBassoon_D1_v2_rr1.wav) | film |
| [`Woodwinds/Bassoon/stac/PSBassoon_D1_v2_rr2.wav`](https://github.com/sgossner/VSCO-2-CE/blob/440300901dfe9275fd84e0b7763af1f8443ae62e/Woodwinds/Bassoon/stac/PSBassoon_D1_v2_rr2.wav) | film |
| [`Woodwinds/Bassoon/stac/PSBassoon_E2_v2_rr1.wav`](https://github.com/sgossner/VSCO-2-CE/blob/440300901dfe9275fd84e0b7763af1f8443ae62e/Woodwinds/Bassoon/stac/PSBassoon_E2_v2_rr1.wav) | title + film |
| [`Woodwinds/Bassoon/stac/PSBassoon_E2_v2_rr2.wav`](https://github.com/sgossner/VSCO-2-CE/blob/440300901dfe9275fd84e0b7763af1f8443ae62e/Woodwinds/Bassoon/stac/PSBassoon_E2_v2_rr2.wav) | film |
| [`Woodwinds/Bassoon/stac/PSBassoon_F1_v2_rr1.wav`](https://github.com/sgossner/VSCO-2-CE/blob/440300901dfe9275fd84e0b7763af1f8443ae62e/Woodwinds/Bassoon/stac/PSBassoon_F1_v2_rr1.wav) | film |
| [`Woodwinds/Bassoon/stac/PSBassoon_F1_v2_rr2.wav`](https://github.com/sgossner/VSCO-2-CE/blob/440300901dfe9275fd84e0b7763af1f8443ae62e/Woodwinds/Bassoon/stac/PSBassoon_F1_v2_rr2.wav) | film |
| [`Woodwinds/Bassoon/sus/PSBassoon_A#1_v1_1.wav`](https://github.com/sgossner/VSCO-2-CE/blob/440300901dfe9275fd84e0b7763af1f8443ae62e/Woodwinds/Bassoon/sus/PSBassoon_A%231_v1_1.wav) | film |
| [`Woodwinds/Bassoon/sus/PSBassoon_A1_v1_1.wav`](https://github.com/sgossner/VSCO-2-CE/blob/440300901dfe9275fd84e0b7763af1f8443ae62e/Woodwinds/Bassoon/sus/PSBassoon_A1_v1_1.wav) | film |
| [`Woodwinds/Bassoon/sus/PSBassoon_C#1_v1_1.wav`](https://github.com/sgossner/VSCO-2-CE/blob/440300901dfe9275fd84e0b7763af1f8443ae62e/Woodwinds/Bassoon/sus/PSBassoon_C%231_v1_1.wav) | film |
| [`Woodwinds/Bassoon/sus/PSBassoon_C2_v1_1.wav`](https://github.com/sgossner/VSCO-2-CE/blob/440300901dfe9275fd84e0b7763af1f8443ae62e/Woodwinds/Bassoon/sus/PSBassoon_C2_v1_1.wav) | film |
| [`Woodwinds/Clarinet/stac/DCClar_stac_A#2_v1_rr1_sum.wav`](https://github.com/sgossner/VSCO-2-CE/blob/440300901dfe9275fd84e0b7763af1f8443ae62e/Woodwinds/Clarinet/stac/DCClar_stac_A%232_v1_rr1_sum.wav) | film |
| [`Woodwinds/Clarinet/stac/DCClar_stac_A#3_v1_rr1_sum.wav`](https://github.com/sgossner/VSCO-2-CE/blob/440300901dfe9275fd84e0b7763af1f8443ae62e/Woodwinds/Clarinet/stac/DCClar_stac_A%233_v1_rr1_sum.wav) | film |
| [`Woodwinds/Clarinet/stac/DCClar_stac_D3_v1_rr1_sum.wav`](https://github.com/sgossner/VSCO-2-CE/blob/440300901dfe9275fd84e0b7763af1f8443ae62e/Woodwinds/Clarinet/stac/DCClar_stac_D3_v1_rr1_sum.wav) | film |
| [`Woodwinds/Clarinet/stac/DCClar_stac_D3_v1_rr2_sum.wav`](https://github.com/sgossner/VSCO-2-CE/blob/440300901dfe9275fd84e0b7763af1f8443ae62e/Woodwinds/Clarinet/stac/DCClar_stac_D3_v1_rr2_sum.wav) | film |
| [`Woodwinds/Clarinet/stac/DCClar_stac_D4_v1_rr1_sum.wav`](https://github.com/sgossner/VSCO-2-CE/blob/440300901dfe9275fd84e0b7763af1f8443ae62e/Woodwinds/Clarinet/stac/DCClar_stac_D4_v1_rr1_sum.wav) | film |
| [`Woodwinds/Clarinet/stac/DCClar_stac_F3_v1_rr1_sum.wav`](https://github.com/sgossner/VSCO-2-CE/blob/440300901dfe9275fd84e0b7763af1f8443ae62e/Woodwinds/Clarinet/stac/DCClar_stac_F3_v1_rr1_sum.wav) | film |
| [`Woodwinds/Clarinet/stac/DCClar_stac_F3_v1_rr2_sum.wav`](https://github.com/sgossner/VSCO-2-CE/blob/440300901dfe9275fd84e0b7763af1f8443ae62e/Woodwinds/Clarinet/stac/DCClar_stac_F3_v1_rr2_sum.wav) | film |
| [`Woodwinds/Clarinet/susLong/DCClar_susLong_A#2_v1_rr1_sum.wav`](https://github.com/sgossner/VSCO-2-CE/blob/440300901dfe9275fd84e0b7763af1f8443ae62e/Woodwinds/Clarinet/susLong/DCClar_susLong_A%232_v1_rr1_sum.wav) | film |
| [`Woodwinds/Clarinet/susLong/DCClar_susLong_A#3_v1_rr1_sum.wav`](https://github.com/sgossner/VSCO-2-CE/blob/440300901dfe9275fd84e0b7763af1f8443ae62e/Woodwinds/Clarinet/susLong/DCClar_susLong_A%233_v1_rr1_sum.wav) | title + film |
| [`Woodwinds/Clarinet/susLong/DCClar_susLong_D3_v1_rr1_sum.wav`](https://github.com/sgossner/VSCO-2-CE/blob/440300901dfe9275fd84e0b7763af1f8443ae62e/Woodwinds/Clarinet/susLong/DCClar_susLong_D3_v1_rr1_sum.wav) | title + film |
| [`Woodwinds/Clarinet/susLong/DCClar_susLong_F3_v1_rr1_sum.wav`](https://github.com/sgossner/VSCO-2-CE/blob/440300901dfe9275fd84e0b7763af1f8443ae62e/Woodwinds/Clarinet/susLong/DCClar_susLong_F3_v1_rr1_sum.wav) | title + film |
| [`Woodwinds/Flute/expvib/LDFlute_expvib_A3_v1_1.wav`](https://github.com/sgossner/VSCO-2-CE/blob/440300901dfe9275fd84e0b7763af1f8443ae62e/Woodwinds/Flute/expvib/LDFlute_expvib_A3_v1_1.wav) | film |
| [`Woodwinds/Flute/expvib/LDFlute_expvib_A4_v1_1.wav`](https://github.com/sgossner/VSCO-2-CE/blob/440300901dfe9275fd84e0b7763af1f8443ae62e/Woodwinds/Flute/expvib/LDFlute_expvib_A4_v1_1.wav) | film |
| [`Woodwinds/Flute/expvib/LDFlute_expvib_C4_v1_1.wav`](https://github.com/sgossner/VSCO-2-CE/blob/440300901dfe9275fd84e0b7763af1f8443ae62e/Woodwinds/Flute/expvib/LDFlute_expvib_C4_v1_1.wav) | title + film |
| [`Woodwinds/Flute/expvib/LDFlute_expvib_E3_v1_1.wav`](https://github.com/sgossner/VSCO-2-CE/blob/440300901dfe9275fd84e0b7763af1f8443ae62e/Woodwinds/Flute/expvib/LDFlute_expvib_E3_v1_1.wav) | film |
| [`Woodwinds/Flute/expvib/LDFlute_expvib_E4_v1_1.wav`](https://github.com/sgossner/VSCO-2-CE/blob/440300901dfe9275fd84e0b7763af1f8443ae62e/Woodwinds/Flute/expvib/LDFlute_expvib_E4_v1_1.wav) | title + film |
| [`Woodwinds/Flute/stac/LDFlute_stac_A3_v2_rr1.wav`](https://github.com/sgossner/VSCO-2-CE/blob/440300901dfe9275fd84e0b7763af1f8443ae62e/Woodwinds/Flute/stac/LDFlute_stac_A3_v2_rr1.wav) | film |
| [`Woodwinds/Flute/stac/LDFlute_stac_A4_v2_rr1.wav`](https://github.com/sgossner/VSCO-2-CE/blob/440300901dfe9275fd84e0b7763af1f8443ae62e/Woodwinds/Flute/stac/LDFlute_stac_A4_v2_rr1.wav) | film |
| [`Woodwinds/Flute/stac/LDFlute_stac_A4_v2_rr2.wav`](https://github.com/sgossner/VSCO-2-CE/blob/440300901dfe9275fd84e0b7763af1f8443ae62e/Woodwinds/Flute/stac/LDFlute_stac_A4_v2_rr2.wav) | film |
| [`Woodwinds/Flute/stac/LDFlute_stac_C4_v2_rr1.wav`](https://github.com/sgossner/VSCO-2-CE/blob/440300901dfe9275fd84e0b7763af1f8443ae62e/Woodwinds/Flute/stac/LDFlute_stac_C4_v2_rr1.wav) | film |
| [`Woodwinds/Flute/stac/LDFlute_stac_E4_v2_rr1.wav`](https://github.com/sgossner/VSCO-2-CE/blob/440300901dfe9275fd84e0b7763af1f8443ae62e/Woodwinds/Flute/stac/LDFlute_stac_E4_v2_rr1.wav) | film |
| [`Woodwinds/Oboe/Vib/Oboe_Vib_F3_v1_Main.wav`](https://github.com/sgossner/VSCO-2-CE/blob/440300901dfe9275fd84e0b7763af1f8443ae62e/Woodwinds/Oboe/Vib/Oboe_Vib_F3_v1_Main.wav) | film |

## Runtime and typography · 运行环境与字体

Installed separately. These works keep their respective licenses. No installer, typeface or static library is redistributed here.

- [Python](https://www.python.org/psf/license/) and [Qt for Python / PySide6](https://doc.qt.io/qtforpython-6/licenses.html) for scripting, painting and an OpenGL context.
- [NumPy](https://numpy.org/), [SciPy](https://scipy.org/), [SoundFile / libsndfile](https://python-soundfile.readthedocs.io/) and [OpenCV](https://opencv.org/) for arrays, signals, sound I/O and image processing.
- [FFmpeg](https://ffmpeg.org/legal.html) and [x264](https://www.videolan.org/developers/x264.html) run as external tools. Use a locally licensed build. No encoder binary is included.
- [Source Han Serif SC](https://github.com/adobe-fonts/source-han-serif) by Adobe and contributors (SIL OFL 1.1). Microsoft YaHei, Consolas, Tahoma and other installed Windows fonts are resolved by Qt under local font licenses. The film and stills contain rendered pixels only.
- The fictional desktops and applications are drawn by the film code. Product and service names identify third-party tools and sources. No affiliation or endorsement is implied.
