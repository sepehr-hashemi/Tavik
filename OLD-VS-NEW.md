# Old vs new production document for FILM01 "Takhte-nard": differences and improvements

[فارسی](OLD-VS-NEW.fa.md) · [Back to Tavik](README.md) · [How to use Tavik](HOW-TO-USE.md)

December 11, 2026 · Sepehr Hashemi · English translation of the [Persian original](OLD-VS-NEW.fa.md)

> **The files this document compares:**
> - Old document: [the original FILM01 scenario](examples/FILM01_takhte-nard/case-study/FILM01_original_scenario_FA.md)
> - New document: [FILM01 production package](examples/FILM01_takhte-nard/production-package/FILM01_production_package_FA.md) · [thirty-year frame table](examples/FILM01_takhte-nard/production-package/FILM01_thirty_year_frames_FA.md) · [six-round audit log](examples/FILM01_takhte-nard/production-package/FILM01_audit_and_simulation_FA.md)
> - The method the new document was built with: [Tavik](README.md)
>
> The FILM01 files are in Persian. Years are in the Iranian (Solar Hijri) calendar: 1375 is 1996 and 1405 is 2026. "Death" translates عزرائیل (Azrael), the angel of death in Persian folk culture.

## Executive summary

The new document keeps the old document's story but turns it from a creative treatment into a tested production package. The old document had an idea, a script and prompts. The new one covers the whole production pipeline of the guide «راهنمای جامع ساخت ویدیو با هوش مصنوعی» (*A Complete Guide to Making Video with AI*) in 20 sections and went through six audit rounds before delivery.

Five main changes:

- **The story logic was fixed.** The day of the deal is the man's birthday. Every year shows the same autumn sunset and the same calendar date, 18 Mehr, so "Next year. Same day." holds in the picture too.
- **The high-risk AI moves were removed.** Death does not walk, his hand never touches the man's, his face never speaks, and no clip is generated from the last frame of the clip before.
- **Timing became frame-exact.** Audio is locked before picture, and every year of the hyperlapse is a whole number of frames and exactly one tick-tock pair.
- **The camera was designed for a phone.** Instead of one fixed frame, five camera setups on one axis and 17 cuts; faces and hands become readable on a small screen.
- **The document has tested itself.** Round zero found 22 issues in the old document itself; the next five rounds found 50 more in drafts of the new one. Of these 72 issues, 71 were fixed and one was kept with a stated reason.

The cost of these changes is clear too: Flow clips went from 8 to 15, and a few of the old document's stylistic ideas were dropped (see "Costs and trade-offs").

## The two documents at a glance

Both documents make the same film. They differ in precision, in coverage and in how much risk they leave for production with AI tools.

| Topic | Old document | New document |
| --- | --- | --- |
| Type | Creative treatment and prompt bank in 8 sections | Production package in 20 sections in pipeline order, plus a "thirty-year frames" tab and an "audit and simulation" tab |
| Length | 80 s, with an end card | 78 s with no end card, looping back to the start; portfolio version with end card 79 s |
| Timing precision | Seconds with decimals (0:04.5) | Minutes:seconds:frames at 24 fps (00:02:12) |
| Camera | One fixed frame until 1:05 and one angle change | Five camera setups on one axis; 17 cuts and 12 angle changes |
| Video clips | 8 Flow prompts; four shots (2, 3, 4 and 9) start from the previous shot's last frame; shot 8 has no start frame | 15 Flow clips, each from an approved keyframe |
| Keyframes | Only 6 axis images and 25 hyperlapse branches | 15 keyframe rows under a two-generation limit, plus 31 yearly frames |
| Death | An old man in an overcoat with a white beard; walks, sits, takes the dice from the man's hand and speaks at the end with a full face | A faceless hooded figure; does not walk, touches no one; inside the hood there is only darkness |
| Lip-sync | Death's two key lines with a full face in shot 8 | None for Death; only two short lines for the man |
| Subtitles | English only | Persian and English; an SRT file with 9 cues |
| 9:16 safe zone | Rough percentages (15% right, 20% bottom) | Pixel area x 65–960 and y 250–1580, fixed boxes for the hood, the board and the face, and a guide PNG |
| Sound | A sound table, after picture | Audio locked before picture; a guide audio track and 175 markers |
| Plan and budget | None | Dependency order, number of versions per asset, hours-and-credits log |
| Quality control | None | Five viewing passes, 25 likely errors with fixes, 17 seams |
| Ethics and rights | None | A dedicated section |
| Audit | None | Six rounds; 72 issues found and 71 fixed |

## From an idea document to a production package

The new document follows the guide's production pipeline: from brief to publishing, one section per stage. Against these 20 stages, the old document had 2 complete, 13 partial and 5 missing.

| # | Stage in the new document | In the old document | Status in the old document |
| --- | --- | --- | --- |
| 1 | Creative brief: goal, audience, message, feeling, success metric | Technical ID card; goal, audience and message not defined | Partial |
| 2 | Story: logline, contradiction engine, acts, rewatch layers | One-paragraph synopsis | Partial |
| 3 | Two-column script with frame timecodes | Shot-by-shot table | Complete |
| 4 | Reference audio and rhythm grid, before picture | — | Missing |
| 5 | Visual bible: world, style, palette, light | A light arc exists; style only as a [STYLE] placeholder | Partial |
| 6 | Characters with identity blocks and an age table | Short descriptions | Partial |
| 7 | Location, props and a top-down map | A map of frame layers | Partial |
| 8 | 9:16 frame and pixel safe zone | Rough percentages | Partial |
| 9 | Storyboard, animatic and approval gate | — | Missing |
| 10 | Camera language and shot list | A fixed-frame rule | Partial |
| 11 | Prompt bank: 37 blocks with fixed constraints and acceptance criteria | 17 prompts with no acceptance criteria | Partial |
| 12 | Production plan, versions and budget | Only the image-generation rule | Partial |
| 13 | Dialogue and lip-sync method | AI voice settings | Partial |
| 14 | Editing and compositing with a track layout | General editing rules | Partial |
| 15 | Upscale, color and grain | Only a color-temperature arc | Partial |
| 16 | Sound design and mix | Sound table | Complete |
| 17 | Quality control | — | Missing |
| 18 | Export, hook test and publishing | Publishing plan with no export specs | Partial |
| 19 | Ethics and rights | — | Missing |
| 20 | Production checklist | — | Missing |

The most important gaps are the ones that make production cheap and predictable: audio locked before picture, an animatic before Flow, and quality control before publishing.

## The old document's hidden problems

On paper the old document looked complete. When each line was measured against the story logic, the frame grid and what AI tools can really do, problems came out that would have cost money on the day of production. The table lists the most important ones; the full list of 22 "round 0" issues is in the new document's "audit and simulation" tab.

| Category | Problem in the old document | Consequence | Fix in the new document |
| --- | --- | --- | --- |
| Story logic | Death says "Next year. Same day." but the window showed a different season every year | The "same day" promise broke in the picture; in the third decade the window color changed every 0.67 s | Every year is an autumn sunset; the day of the deal = the man's birthday; the calendar stays on 18 Mehr |
| Story logic | Death was to be seen "only from behind until shot 8", but in shot 1 he walked toward the camera from the back-left door | His face was seen before the reveal | Death is seated from the first frame and never walks |
| Story logic | Three different hook texts: «تخته‌نرد عزرائیل» ("Death's backgammon"), "Death played backgammon." and «عزرائیل تخته‌نرد بازی می‌کرد.» ("Death used to play backgammon.") | The hook had no single message, and all three gave the secret away before it was seen | One text: «هنوز ندیده کی روبه‌روش نشسته.» ("He hasn't seen yet who's sitting across from him.") |
| Believability | A woman and a child at the table of a traditional teahouse in 1375 (1996) | Teahouses of that period were male spaces | The family appears only in the back-left doorway; the distance between them reads better too |
| Continuity | The man's clothes changed on every axis (sweater, cardigan, olive jacket, overcoat) | His identity shifted between years | The same wool jacket for thirty years; it only wears out |
| Timing | Years of 1.3 s and 0.7 s, i.e. 31.2 and 16.8 frames; a 70 BPM clock gave about 1.5 beats per year | Cuts fell between frames and the "cut on the tick" rule could not be carried out | A grid of 32 / 24 / 16 frames with a 90 / 120 / 180 BPM clock |
| Sound | Fluorescent hum at 0:49 but the 1390 frame at 0:48.33; the 1398 laugh at 0:56 but its frame at 0:55.67 | Sound and picture fell apart | Every sound point was calculated from the frame grid |
| AI feasibility | Shot 3: eight seconds at 4 to 8 times speed | 32 to 64 seconds of raw footage needed; every Flow clip is eight seconds | A natively time-lapse clip at 1.0x speed, with a Speed Curve only at the end |
| AI feasibility | Shots 2 to 4 each from the last frame of the shot before; shot 4 the fourth link of the chain | Quality loss compounding down to depth 4 | Every clip from a fixed keyframe; depth at most 1 |
| AI feasibility | Shot 8, the most important shot in the film, with no start frame | Text-to-video; face and light could not be controlled | Keyframe KF\_E is made and approved before Flow |
| AI feasibility | Death takes the dice from beside the man's hand | Two hands touching or close together is one of the most error-prone actions in AI video | Two finger taps on the board; no contact at all |
| AI feasibility | The board's lid closing fully toward the camera | Complex physics in the last shot | Cut to black when the lid covers half the frame, on a sound hit |
| Lip-sync | The prompts for shots 2 and 7 asked for no mouth movement for the man's dialogue | The man's voice would sit on a closed mouth | A silent lip shape in the prompt and a method for fitting the voice |
| Subtitles | English only; "One game. Win, you get one more year." changed the meaning of the Persian line, and "Thirty years, you won" lost the double meaning of the ending | Muted Persian-speaking viewers were left behind and the key line died in translation | Bilingual subtitles; "You won thirty years. You lost thirty years." |
| Color | The cold grade was only on the main track, but in shots 7 to 9 Death is inside the clip itself | Death's warm light, which carries the meaning of the ending, would turn cold | A masked, ungraded copy of Death |
| Continuity | In the 1405 hyperlapse Death appeared and vanished within 0.3 s and came back right away in shot 7 | A jump and a flicker in under a second | He appears in 1405 and does not leave again |
| Image | "22 notebooks", "30 notebooks" in the prompts | Image models do not count numbers accurately | Notebook height relative to the man's body (wrist, elbow, shoulder, head) |
| Frame | A "20% bottom, 15% right" safe zone with no source | The position of elements on the real frame was never checked | A pixel area based on current sources and a guide PNG |

## Story, hook and ending

The story is the same story. The new document only made it more logical, more readable and loopable.

| Topic | Old document | New document | Why it is better |
| --- | --- | --- | --- |
| Day of the deal | An unspecified day; a different season in the window every year | The man's thirtieth birthday; every year an autumn sunset and 18 Mehr | "Same day" can be seen, and the family's cakes are for the man's own birthday |
| Opening | At second 1 the door opens, Death enters and sits down | Death is seated across from the man from the first frame and the man has not yet seen him | From second zero the viewer knows something the hero does not |
| Hook text | Three different versions, all giving the secret away | «هنوز ندیده کی روبه‌روش نشسته.» until 00:02:10 | It leads the eye to the hood and fades out just before the man sees him |
| Acts | Act names with no narrative role | Hook, Setup, Conflict, Development, Climax, Resolution, with timecodes and "what the viewer understands" | Every second has a narrative job |
| Counting the wins | "Thirty times" | "The thirty-first win" (1375 + thirty years = 31 games) | "You won thirty years" becomes exact: he bought thirty years of life |
| Ending | 6 s of black; the first new sound 3.5 s into the black; an end card | 4 s of black; the board's latch 2 s into the black; the die stops half a second before the end; no end card | In a loop the Reel returns to the first shake of the dice; the end of the film is the start of the next round |
| Muted viewer | The final twist only through sound | Two sound captions in the black: "the board's latch opens", "a die rolls" | The message of the ending gets through without sound too |

**Rewatch layers.** The old document had several layers scattered around (the family, the tea-price board, the notebooks, the tea steam). The new document lists seven layers explicitly, so each one is built into the picture on purpose: the family at the door, the birthday cakes, the wall of notebooks that covers the doorway, the tea-price board from 20 to 50,000 tomans, Death's constant warm light, the teahouse renovated three times, and the mustard color that passes from the boy's sweater to the grandchild's blanket.

## Death: from an old man in an overcoat to a faceless figure

The new document designs Death so that he does not need the hardest things in AI video at all: walking, sitting down, touching, and speaking with a face.

| Feature | Old document | New document |
| --- | --- | --- |
| Look | A tall old man in a dark overcoat with a white beard; no scythe | A tall figure in a black hooded robe, bony hands, a scythe beside his shoulder; inside the hood only darkness |
| Entrance and exit | Walks in from the back-left door, sits, stands up and walks out of the door | Seated from the first frame; appears and disappears with a lamp flicker or a hard cut |
| Movement | Reaches out and takes the dice from beside the man's hand | Only his hand moves: two taps on the board, moving a checker, closing the board's lid; it never touches the man's hand |
| Face | In shot 8 his full face is seen and he speaks two key lines | Never has a face; in SH08a we see inside the hood for the first time, and there is only darkness |
| Dialogue | Two final lines with his face visible, i.e. lip-sync at the most important moment | Five lines, none with lip-sync |
| Light | A constant warm rim light | The same, plus a masked ungraded copy so the warm light does not turn cold at the end |
| Definition for the tools | Free description in each prompt | Identity block CH02, repeated word for word in every prompt |

Three practical advantages of this change:

- **Less movement risk.** Walking, sitting down and taking an object from beside someone else's hand are among the most error-prone actions for Flow; none of them is in the film anymore.
- **Lip-sync almost gone.** Five of the film's seven lines belong to someone with no face.
- **Readable on a phone.** The black silhouette of the hood against a warm background reads even at thumbnail size. To make sure, the document includes a "squint test" and an optional Light Wrap layer.

The meaning of the ending got stronger too: when we finally see inside the hood, there is nothing there.

## Camera language: from one fixed frame to five setups on one axis

The old document had a single frame until 1:05. On a phone, the man's face in that frame is about 320 by 200 pixels, and his fear, hope and laughter stay too small. The new document defines five camera setups that all stay on one side of the axis between the man and Death, and brings the film to 17 cuts with 12 angle changes.

| Setup | Lens and framing | Its job in the story | Cuts |
| --- | --- | --- | --- |
| A home frame | 35mm, at the man's eye level | Every time jump: the deal, the games, the night, the thirty years | 7 |
| B over the shoulder | 50mm, the man's face in MCU, the hood a soft blur at the right edge | His face when he speaks or listens | 4 |
| I insert | 50mm macro, from above the board | Death's finger at the deal, the man's finger at the win | 2 |
| T top-down | 24mm, straight down | The man's world shrinks to the size of a table | 1 |
| L inside the board | 18mm, from the floor of the board looking up | The first look inside the hood, and the board closing | 2 |

Six continuity rules keep these angle changes from confusing the viewer:

1. **One axis.** In every cut the man looks toward the right of the frame and Death toward the left; no image is ever flipped.
2. **Time passes only in A.** Every time the viewer returns to the home frame, they understand that time has passed. This keeps the old document's core idea (a hyperlapse in one frame).
3. **Locked camera.** No cut has a camera move; the angle changes only with a hard cut.
4. **Death's ladder.** First from behind (A), then a soft blur at the shoulder (B), then only a finger (I), and finally from the front and below (L).
5. **The one-minute mirror.** The cut to B at 00:02:12 (young, «وقتشه.», "It's time.") and at 01:02:12 (old, «بازم... بردم!», "Again... I won!") with the same framing and the same head size; whatever differs is the thirty years.
6. **Cut on sound or movement.** Every angle change lands on a sound or movement event; the cut is felt but not seen.

The old document's key moment stayed too: at 01:05:00 the first look from inside the board comes with the film's first absolute silence.

## Shot list and keyframes: one action per clip

Each shot in the old document asked for several actions in a few seconds, and the next shot started from the last frame of that shot. Shot 1 alone asked for five things in five seconds: the door opening, walking, sitting down, the steam, and the man freezing. In the new document each shot was split into cuts with one main action, and each cut starts from an approved keyframe.

| Old shot | Start frame in the old document | New cuts | Start frame in the new document |
| --- | --- | --- | --- |
| 1 Deal (0 to 5 s) | Axis 1 | SH01a (A), SH01b (B) | KF\_A; KF\_B1 to KF\_B2 |
| 2 Deal (5 to 12) | Last frame of shot 1 | SH02a (I), SH02b (B) | KF\_I; KF\_B2 |
| 3 First game (12 to 20) | Last frame of shot 2 | SH03 (A), SH03b (I) | KF\_A to KF\_C; KF\_I2 |
| 4 First game (20 to 24) | Last frame of shot 3 | SH04 (A), SH04b (A) | KF\_C; ANCHOR |
| 5 Practice (24 to 31) | Axis 1 with an empty chair | SH05a (A), SH05b (T) | ANCHOR to KF\_D; KF\_T |
| 6 Thirty years (31 to 1:01) | 30 still images | SH06 (A) | 30 still images on the frame grid |
| 7 Ending (1:01 to 1:05) | 1405 with a Death layer | SH07a (A), SH07b (B) | KF\_F; KF\_H |
| 8 Ending (1:05 to 1:12) | None (text-to-video) | SH08a (L), SH08b (B) | KF\_E; KF\_H |
| 9 Ending (1:12 to 1:14) | Last frame of shot 8 | SH09 (L) | KF\_E |
| 10 Black | — | SH10 | — |

Three rules hold this structure together:

- **Never start from the last frame of the previous clip.** In the old document shot 4 was the fourth link in a video chain, and at every link the quality and frame geometry slipped a little. In the new document every clip starts from the keyframe itself.
- **At most two generations.** The old document had this rule only for the yearly photos. The new document extends it to all 15 keyframe rows: every generation or edit with Nano Banana is one generation, a composite is zero, and no frame is more than two generations away from ANCHOR.
- **A fallback for every failure.** If Frames-to-Video does not accept an end frame: Image-to-Video and at most one Extend. If the model makes a face inside the hood: a mask from the keyframe itself. If the model adds extra action in the last seconds: cut before the drift.

Shot 3 is the clearest example of this change. The old document asked for eight seconds at 4 to 8 times speed, i.e. 32 to 64 seconds of raw footage, while Flow makes eight seconds at a time. The new document asks Flow for the time-lapse itself and only slows down the last half second.

## Frame-exact timing and the thirty-year hyperlapse

In the new document every year of the hyperlapse is a whole number of frames and exactly two clock beats. In the old document no year was a whole number of frames or of beats. That is why the old document's good rule, "cut on the tick", could not be carried out in practice.

| Decade | Year in the old document | Frames at 24 fps | Clock beats per year (old) | Year in the new document | New clock | Beats per year (new) | Setar speed |
| --- | --- | --- | --- | --- | --- | --- | --- |
| First (1376–1385) | 1.3 s | 31.2 | about 1.5 | 32 frames (1.33 s) | 90 BPM | 2 | 1.0x |
| Second (1386–1395) | 1.0 s | 24 | about 1.6 | 24 frames (1.00 s) | 120 BPM | 2 | 1.3x |
| Third (1396–1405) | 0.7 s | 16.8 | about 1.5 | 16 frames (0.67 s) | 180 BPM | 2 | 2.0x |

The old document's beats are calculated with its own 70 BPM base clock and its own 1.0x / 1.35x / 1.80x acceleration. The three decades of the new document add up to 720 frames, exactly 30.00 seconds; the clock speeds up to 1.5, 2 and 3 times real time, and no cut falls between two frames.

**Death's yearly appearance.** The old document brought him in for 0.3 to 0.4 seconds in the middle of each year and dropped a tick; in the third decade that was about half of each year. The new document brings him in exactly on the "tock", for a quarter of the year: 8, 6 and 4 frames. His presence always has the same relative length and lands on a beat.

**Sound points were calculated from the grid, not guessed:**

| Event | Old document | Actual frame of that year | New document |
| --- | --- | --- | --- |
| Fluorescent hum starts (1390) | 0:49 | 0:48.33 | 00:48:08 |
| Baby's laugh (1398) | 0:56 | 0:55.67 | 00:55:16, in place of that year's tock |
| Hum stops and LED arrives (1401) | — | — | 00:57:16 |
| Music and clock cut dead (1405) | 1:00.8 | 1:00.33 | 01:00:08, the first frame of 1405 |

To be sure, the guide audio track was checked with automatic beat detection: 57 clock beats in the hyperlapse, zero frames of placement error.

## Sound, dialogue and lip-sync

In the old document sound was designed at the end; in the new one sound is locked first and the picture is built on it. This film's rhythm comes from the clock; if a cut changes length after the clips are made, an expensive Flow clip has been wasted.

| Topic | Old document | New document |
| --- | --- | --- |
| Order of work | Sound table in section 7, after picture | First the seven temporary dialogue lines, the setar and the "mother clock" track; then the animatic on these three layers |
| Suno setar | 70 BPM, unrelated to the length of the years | A pulse around 90 BPM, in time with the first decade's clock; if it wobbles at 2.0x, it is muted in the third decade |
| Family sounds | A baby crying, clapping and birthday cheers throughout the first decade | Only three sounds: a cry in 1376, one clap in 1380, and the baby's laugh in 1398 that takes the place of the clock's tock |
| Flow audio | Not controlled | Every prompt has "Ambient sound only, no voices" and Flow's audio is reference only |
| Death's lines | The last two lines with a full face and lip-sync | Five lines, none needing lip-sync |
| The man's lines | In a wide frame, with no lip movement in the prompt | Two short lines in B; a silent lip shape in the prompt; voice repositioning first, and lip-sync for those few seconds only if that fails |
| Character voice recording | AI voice settings; Speech-to-Speech only for the old man | The maker's own performance and Speech-to-Speech; diacritized text and transliteration for every line |
| Speech timing | Assumed | Simulated by counting syllables; two lines that ran past a subtitle or a flicker were moved |
| Ending sound | A chair scraping and three footsteps (Death walks) | The flicker hum and the door closing; the same signature of his leaving as in the first minute |
| Final loudness | Layer levels | The same levels + a −14 LUFS target and true peak below −1 dBTP |

The big advantage here is that the film's most important line, «سی سال بردی. سی سال باختی.» ("You won thirty years. You lost thirty years."), no longer depends on the quality of Persian lip-sync: the first half is spoken over the darkness inside the hood, and the second from off-screen over the man's face.

## Prompts, the 9:16 frame and acceptance criteria

In the old document each prompt was written separately. In the new document prompts are built from fixed blocks, because consistency only comes from word-for-word repetition. Every output is also accepted or rejected against a clear criterion.

| Part of the prompt | Old document | New document |
| --- | --- | --- |
| Style | A [STYLE] placeholder to be filled in later | The winning sentence of the style test (Dutch Golden Age oil painting with chiaroscuro), word for word at the end of every image prompt |
| Character identity | Free descriptions that differed on each axis | Blocks CH01 to CH05 and an age table for the man, with a ready prompt add-on for every five years |
| Fixed constraints | "No text clutter" on the first axis only | No text, exactly two dice, no face inside the hood, the man never looks at the door, the tea steam a single thin thread |
| Direction in the frame | No rule needed; the film had one angle | Always "right/left edge of the frame"; never "his left shoulder" for someone facing the camera |
| Object counts | "22 notebooks" | Notebook height relative to the man's body |
| Acceptance criteria | None | For every keyframe; for example ANCHOR: foreground chair empty and a third of it out of frame, right edge of the board before x 680, calendar and board blank |
| Count | 17 prompts | 37 prompt and identity blocks, checked by script: all 19 prompts with the hood have the "no face" constraint, and all dice are "two dice" |

**The 9:16 frame and safe zone.** The old document kept the right 15% and the bottom 20% of the frame clear. The new document turned these percentages into pixel values on a 1080×1920 frame and set fixed boxes for three critical elements: Death's hood, the board and the man's face. When these boxes were placed on the real frame, the hood and the board turned out to overlap by 50 pixels. Now a guide PNG on CapCut's top track checks every frame, and a "squint test" checks the hood's readability at thumbnail size.

**Prompt library.** Every prompt that produced an approved output is saved next to it under the same file name, and file and folder naming is defined. The library can be reused for later films.

## Editing, color and quality control

The old document said what feeling to create; the new one says exactly what to do in CapCut and how to tell that it worked.

**Editing and compositing:**

- A fixed track layout: V1 clips and images, V2 the Death layer, V3 the calendar, V4 the tea-price board, V5 and V6 the subtitles, V7 the frame guide; A1 to A5 audio.
- An exact recipe for the lamp flicker: four frames at Brightness about −80, −90, 0 and −85, then a hard cut.
- A hyperlapse shortcut: build one whole decade, duplicate it twice, then swap the images with Replace. Placing 60 clips of exact length by hand is not realistic.
- Every cut lands on a marker from the guide audio track.

**Upscale and color.** The old document had no upscale step, while Flow clips are made at 720p and the output is 1080×1920. The new document has a fixed order for upscale, color correction, period grades and grain, with a Temperature and Saturation table for the five light periods, set from exact timecodes rather than gradual keyframes.

**Quality control**, which the old document did not have, uses three tools:

| Tool | Size | What it does |
| --- | --- | --- |
| Five viewing passes | 5 passes | Once like a viewer, once frame by frame on the cuts, once muted, once sound only, once inside Instagram on a phone |
| Likely-errors table | 25 rows | Every common AI error with where it can happen and its fix: a third die, a melted checker, a face inside the hood, garbled text, reversed eyelines, disconnected Persian letters, and more |
| Seam checklist | 17 seams | For every cut, what must match on both sides, including the loop from the end back to the start |

A safety check was added too: the film has only one four-frame flicker, and Death's appearances in the hyperlapse are at most 1.5 per second, below the common threshold of three flashes per second.

## Production plan, budget and ready files

The old document did not say where to start or how much it would cost. The new document orders production by dependencies, not by story order, and no stage starts before the one before it is approved.

1. Audio lock: temporary dialogue, setar, mother clock track.
2. Roots: ANCHOR, DEATH\_PNG, the KF\_A and KF\_B1 composites.
3. Animatic v1 to check timing.
4. The ending's hero frames: AX6, KF\_F, KF\_H, KF\_E.
5. The axes, then the other keyframes, then the 25 branches.
6. Animatic v2 with real frames, and the approval gate.
7. Flow: first the ending's hero cuts, then the rest.
8. Final audio, editing, upscale and color, mix, quality control and export.

The logic of this order: the most expensive stage (Flow) comes last and the ending's hero frames come first. If the budget or time runs out, the most important part of the film is already made.

**Production budget (approximate number of generations):**

| Asset | Count | Versions each | Total generations |
| --- | --- | --- | --- |
| ANCHOR and DEATH\_PNG | 2 | 3 to 4 | 8 |
| AX6 | 1 | 4 to 6 | 6 |
| AX2 to AX5 | 4 | 3 | 12 |
| Keyframes | 9 | 3 to 4 | 30 |
| Branches | 25 | 1 to 2 | 38 |
| Flow clips | 15 | 3 to 4 + 25% regeneration | 64 |
| Suno setar | 1 | 4 to 6 | 6 |
| Dialogue voice | 7 lines | 3 takes | 21 |

About 185 generations in total. There is also an hours-and-credits log that records the real cost of each stage; pricing for commissioned films in phase 2 comes from these numbers.

**Ready files delivered with the new document** (the old document had none):

| File | Contents | What it is for |
| --- | --- | --- |
| [FILM01\_GUIDE\_temp\_track.wav](examples/FILM01_takhte-nard/assets/FILM01_GUIDE_temp_track.wav) | 78 s; left channel the clock and heartbeat, right channel a beep on every event | The timing skeleton of the animatic and the edit |
| [FILM01\_markers.csv](examples/FILM01_takhte-nard/assets/FILM01_markers.csv) | 175 frame-accurate markers | Cuts, year starts and Death's windows in CapCut |
| [FILM01\_subtitles\_FA\_EN.srt](examples/FILM01_takhte-nard/assets/FILM01_subtitles_FA_EN.srt) | 9 cues in Persian and English | Ready subtitles with final timing |
| [FILM01\_safe\_zone\_guide\_1080x1920.png](examples/FILM01_takhte-nard/assets/FILM01_safe_zone_guide_1080x1920.png) | Boxes for the hood, the board, the face and the subtitles | Checking every frame on track V7 |

## Publishing and ethics

The seven-day publishing plan comes from the old document and was one of its strengths. The new document aligned it with the new film, added its preconditions and wrote the ethics section that was missing.

| Topic | Old document | New document |
| --- | --- | --- |
| Export specs | None | 1080×1920, 24 fps, H.264, AAC 48 kHz; two files, A (with hook text) and B (without) |
| Hook test with Trial Reels | Yes | Yes, with preconditions: a professional account and "Upload at highest quality" turned on |
| Hook text, version A | «عزرائیل تخته‌نرد بازی می‌کرد.» ("Death used to play backgammon.") | «هنوز ندیده کی روبه‌روش نشسته.» ("He hasn't seen yet who's sitting across from him.") |
| Pinned comment | "The last 6 seconds are black" | "The last four seconds are black", as in the film |
| English caption | Thirty years, you won. | You won thirty years. You lost thirty years. (the same as the subtitle) |
| Carousel cover | Half the face at thirty next to sixty | KF\_B2 next to KF\_H: the same B framing thirty years apart, taken from the film itself |
| Decision for film 2 | Only a Share-to-Reach rule | Three rules: Hold Rate below 65% means the hook has a problem; average watch time below 35 s means the hyperlapse lost the viewer; Share-to-Reach above 2% means repeat the formula |

**Ethics and rights**, the section the old document did not have:

- The AI content label on Instagram stays on.
- No real person's face or voice is used without written consent.
- Commercial use of Suno music depends on the account's plan and is checked before publishing; this film is a portfolio piece for selling services.
- Death (Azrael) is a figure of folk culture, and religious comments are answered with respect.
- The tea-price board prices are symbolic and are not presented as official statistics in Stories.

## Audit and simulation: a document that tested itself

The old document had no review at all. The new document went through six audit rounds, and every round is recorded in the "audit and simulation" tab with the issue, the evidence, the fix and the section that was fixed.

| Round | Focus of the round | Simulations | Issues found | Fixed |
| --- | --- | --- | --- | --- |
| 0 | The old document against the guide's principles | Rebuilding the time grid in code, top-down frame geometry, checking the Reels safe zone | 22 | 22 |
| 1 | A full read of the first draft | Prompt consistency by script, speech timing by syllable count, sightlines on the map | 12 | 12 |
| 2 | The phone viewer and a maker starting tomorrow | The guide audio track with beat detection, boxes on the real frame, the build route of every shot | 14 | 14 |
| 3 | Redesigning the camera setups | Rebuilding the edit from the shot list by script | 14 | 13 (one kept with a reason) |
| 4 | Second by second on a phone, with and without sound | Viewer simulation, production simulation, an audit of every prompt | 5 | 5 |
| 5 | Final read | An audit of the fixed constraints, the cut list and the consistency of the thirty-year tab | 5 | 5 |
| **Total** |  |  | **72** | **71** |

Four examples of issues found only by simulation, not by reading:

- **Dialogue ahead of its subtitle.** By syllable count, Death's second line ended at 9.87 s but its subtitle at 9.75 s, and Death faded out in the middle of "Next year. Same day."
- **The hood on the board.** On the 1080×1920 frame, the frame boxes overlapped by 50 pixels.
- **A long ending.** Six seconds of black with 3.5 s without any event, and an end card that broke the Reel's loop; the result was a 78-second film.
- **Frozen steam.** A one-second still of steaming tea froze the steam, and the door sound played over a door that did not move; it is now a short clip.

The only issue kept on purpose: the number of notebooks is the same in three pairs of years, because the picture shows height, not a count, and the rule "it only goes up" is enough.

## Costs and trade-offs

The new document does not win at everything. This table shows what was traded and why the trade was worth it.

| What was lost | What was gained |
| --- | --- |
| Flow clips went from 8 to 15, and keyframes added a whole stage | Every clip has one simple action and starts from an approved frame; fewer wasted regenerations |
| The purity of the "one frame until 1:05" idea | Faces and hands are readable on a phone; time still passes only in frame A, and the first absolute silence still comes with the shot from inside the board |
| The old document's human, less clichéd Death, whose face we saw at the end | No lip-sync, no movement risk, readable on a phone; and inside the hood, empty darkness |
| Death's physical entrance and exit through the door | Appearing and vanishing with a flicker and a hard cut; the door sound is still the signature of his leaving |
| Hiding the man's reaction to "You lost thirty years" | A smile that slowly freezes and a look that goes back to the board; that look motivates the cut to inside the board |
| The variety of seasons outside the window | The logic of "same day" and the story of the birthday cake; aging, decor and light now show the passing of time |
| The end card in the Instagram version | A seamless Reel loop; the end card stays in the portfolio version |
| A little of the ending's mystery, because of the two sound captions | Muted viewers also get the final twist; if the mystery matters more, these two lines can be removed |
| A short, quick-to-read document | A longer document, but with a production checklist that puts the daily work on one page |

All these trades point the same way: from something that is beautiful on paper to something that can actually be made with Flow, Nano Banana and CapCut and actually seen on a phone.

## Suggested 20-slide outline for NotebookLM

Each row is one slide; the last column says which section of this document its content comes from.

| # | Slide title | Main message | Source section |
| --- | --- | --- | --- |
| 1 | Takhte-nard: from a good treatment to a production plan | The same story, a document you can actually make the film with | Title |
| 2 | Summary at a glance | Five main changes and 72 issues found | Executive summary |
| 3 | The two documents in numbers | 8 sections vs 20, 1 setup vs 5, zero files vs 4 | The two documents at a glance |
| 4 | Pipeline coverage | The old document was missing 5 stages and had 13 only partly | From an idea document to a production package |
| 5 | The old document's story contradictions | "Same day" with different seasons, three hook texts, changing clothes | The old document's hidden problems |
| 6 | What AI could not have made | Eight seconds at 8x speed, the last-frame chain, touching hands | The old document's hidden problems |
| 7 | Day of the deal = birthday | 18 Mehr, an autumn sunset, cakes that are for him | Story, hook and ending |
| 8 | Hook and a looping ending | "He hasn't seen yet who's sitting across from him."; the end of the film is the start of the next round | Story, hook and ending |
| 9 | The new Death | No face, no walking, no lip-sync | Death |
| 10 | Five setups, one axis | A, B, I, T, L and 17 cuts | Camera language |
| 11 | Death's ladder and the one-minute mirror | 00:02:12 and 01:02:12, the same framing thirty years apart | Camera language |
| 12 | From a chain to keyframes | Depth 4 vs depth 1; the two-generation rule | Shot list and keyframes |
| 13 | One action per clip | 10 old shots into 17 new cuts | Shot list and keyframes |
| 14 | The frame grid and the clock | 32/24/16 frames, 90/120/180 BPM, two beats per year | Frame-exact timing |
| 15 | Sound first, then picture | Audio lock, three family sounds, five lines without lip-sync | Sound, dialogue and lip-sync |
| 16 | Prompts with rules | Style and identity blocks, fixed constraints, acceptance criteria, pixel safe zone | Prompts, the 9:16 frame and acceptance criteria |
| 17 | Editing, color and quality control | 7 picture tracks, upscale, 25 likely errors, 17 seams | Editing, color and quality control |
| 18 | Plan, budget and publishing | About 185 generations, 4 ready files, three decision rules for film 2 | Production plan; publishing and ethics |
| 19 | Six audit rounds | 72 issues, 71 fixes; four issues only simulation could see | Audit and simulation |
| 20 | Trade-offs and conclusion | What was lost and why it was worth it | Costs and trade-offs |

If NotebookLM gives you a place to describe or customize the slides, paste this:

```text
Create a 20-slide presentation in English showing what the new production document for the film "Takhte-nard" gains over the old one. Follow the "Suggested 20-slide outline" table exactly: one row per slide, with the same title and in the same order. On each slide give one main message and at most three numbers or pieces of evidence from that row's source section. Show comparisons in two columns, "Old document / New document". Keep the tone professional and free of exaggeration, and make slide 20 state the trade-offs honestly.
```

---

*This comparison belongs to the FILM01 sample and is licensed under [CC BY-NC-ND 4.0](examples/FILM01_takhte-nard/LICENSE). The Tavik method itself is under [CC BY 4.0](LICENSE).*
