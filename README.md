# Tavik

**AI models have no memory. Tavik gives them one.**

[![License: CC BY 4.0](https://img.shields.io/badge/License-CC%20BY%204.0-lightgrey.svg)](LICENSE) [![Sample: CC BY-NC-ND 4.0](https://img.shields.io/badge/Sample-CC%20BY--NC--ND%204.0-lightgrey.svg)](examples/FILM01_takhte-nard/LICENSE) ![Version 1.1.0](https://img.shields.io/badge/version-1.1.0-blue.svg)

[فارسی](README.fa.md) · [How to use](HOW-TO-USE.md) · [Old vs new](OLD-VS-NEW.md) · [Sample package](examples/FILM01_takhte-nard/) · [Changelog](CHANGELOG.md) · [Download ZIP](https://github.com/sepehr-hashemi/Tavik/archive/refs/heads/main.zip)

Tavik is a production standard for making films with AI image, video, voice and music tools, written so that a large language model can run it. You give the instructions to Claude, ChatGPT, Gemini or any other assistant. It takes your idea, asks the few questions that matter, and returns a complete **production package**: a 20-section document you can follow step by step in Nano Banana, Google Flow, Suno, ElevenLabs, CapCut or whatever tools you use, without guessing at any step.

Tavik is built on Sepehr Hashemi's guide «راهنمای جامع ساخت ویدیو با هوش مصنوعی» (*A Complete Guide to Making Video with AI*) and on everything learned while making **FILM01 "Takhte-nard"**, a 78-second short whose production package went through six audit rounds before a single clip was generated: **72 issues found, 71 fixed**. The full FILM01 package is in this repository as a sample of what Tavik produces.

---

## Start here

| I want to | Go to |
| --- | --- |
| Use Tavik in my assistant (about 5 minutes) | **[How to use Tavik](HOW-TO-USE.md)**: which file goes where, three ways to copy it, and first messages ready to paste |
| See what difference it makes | **[Old vs new](OLD-VS-NEW.md)**: the same film planned without a method and with Tavik ([Persian original](OLD-VS-NEW.fa.md)) |
| See a complete sample of what it produces | **[FILM01 sample package](examples/FILM01_takhte-nard/)**: all 20 sections, the audit log and the ready files |
| Copy the instructions right now | [Claude Project instructions](instructions/claude-project/AI_Film_Production_Assistant_Claude_Project_Instructions.md) · [Short instructions](instructions/other-llms/AI_Film_Production_Assistant_Short_Instructions.md) · [Knowledge file](instructions/other-llms/AI_Film_Production_Standard_Knowledge_File.md). Open one and press **Copy raw file** (the two-squares button above the text) |
| Download everything | [ZIP of the whole repository](https://github.com/sepehr-hashemi/Tavik/archive/refs/heads/main.zip) |
| Reuse or adapt Tavik | [License](#license): free to use, adapt and use commercially, with credit |

---

## Contents

- [Start here](#start-here)
- [Before and after: one film, two documents](#before-and-after-one-film-two-documents)
- [The problem Tavik solves](#the-problem-tavik-solves)
- [How it works](#how-it-works)
- [What you get: the production package](#what-you-get-the-production-package)
- [Quick start](#quick-start)
- [Core rules](#core-rules)
- [Scope levels](#scope-levels)
- [The audit loop](#the-audit-loop)
- [The FILM01 sample](#the-film01-sample)
- [Repository structure](#repository-structure)
- [FAQ](#faq)
- [License](#license)

---

## Before and after: one film, two documents

FILM01 was first planned without a method: a creative treatment with a script and prompts. It was then rebuilt with Tavik. Same story, same film. **[Read the full comparison →](OLD-VS-NEW.md)** ([Persian original](OLD-VS-NEW.fa.md)); the summary is below.

| Topic | Old document | New document (Tavik) |
| --- | --- | --- |
| Type | Creative treatment and prompt bank, 8 sections | Production package, 20 sections in pipeline order, plus a 31-year frame table and an audit log |
| Length | 80 s, with an end card | 78 s, loops seamlessly into the first frame; portfolio version with end card 79 s |
| Timing precision | Seconds with decimals (0:04.5) | Minutes:seconds:frames at 24 fps (00:02:12) |
| Camera | One locked frame until 1:05, one angle change | Five camera setups on one axis, 17 cuts, 12 angle changes |
| Video clips | 8 prompts; four shots start from the previous clip's last frame; the most important shot has no start frame | 15 clips, each starting from an approved keyframe |
| Keyframes | Only the hyperlapse stills | 15 keyframe rows with a two-generation limit, plus 31 yearly frames |
| Death (the second character) | Walks in, sits, takes the dice from the man's hand, speaks his key lines with a full face | Faceless hooded figure; never walks, never touches anyone; inside the hood there is only darkness |
| Lip-sync | Death's two key lines with a full face | None for Death; two short lines for the man |
| Subtitles | English only | Persian and English; SRT with 9 cues |
| 9:16 safe zone | Rough percentages | Pixel area plus fixed boxes for the key elements, and a guide PNG |
| Sound | A sound table, designed after the picture | Audio locked before picture; guide track and 175 frame-accurate markers |
| Plan and budget | None | Dependency order, versions per asset, hours-and-credits log |
| Quality control | None | 5 viewing passes, 25 likely errors with fixes, 17 seams |
| Ethics and rights | None | A dedicated section |
| Audit | None | 6 rounds; 72 issues found, 71 fixed |

Some of the hidden problems the old document had, all caught before production:

- **The story contradicted itself.** Death says "Next year. Same day." but the window showed a different season every year.
- **Impossible shots.** An 8-second shot sped up 4 to 8 times needs 32 to 64 seconds of raw footage; a video-model clip is 8 seconds.
- **Quality drift.** Shots 2 to 4 each started from the last frame of the shot before, a chain that degrades at every link.
- **The riskiest AI moves.** Walking, sitting down, one hand taking dice from another, and the film's key line spoken by a face that needed lip-sync.
- **Timing that cannot be cut.** Years lasting 1.3 s and 0.7 s are 31.2 and 16.8 frames at 24 fps, so "cut on the clock tick" could never work.
- **Three different hook texts,** all of which gave the secret away.

The comparison document also lists what was given up, honestly: more video clips (8 → 15), the purity of a single fixed frame, and the old document's more human, less familiar image of Death.

---

## The problem Tavik solves

Most of the quality of an AI video is decided before anyone presses Generate. Image and video models re-guess faces, light and layout in every clip, so a film made of separately generated clips falls apart unless something holds it together. Tavik is that something.

| What goes wrong in AI video | What Tavik does |
| --- | --- |
| Faces, costumes and light change between clips | Identity and style blocks repeated word for word; one approved keyframe per clip; one constant costume per character |
| Quality drifts as clips are chained | No clip starts from another clip's last frame; no image more than two generations from its mother image (ANCHOR) |
| Objects melt, hands break | One action and at most one camera move per clip; a table of high-risk scenes with safer alternatives |
| Garbled text and logos | No text inside AI images; all text added in the editor |
| Lip-sync in Persian and other languages | Dialogue designed off-face where possible; separate voice track; lip-sync only for the few seconds that need it |
| Cuts off the beat, sound out of sync | Audio locked first; every cut and sound on a whole frame; tempos chosen so beats fall on whole frames |
| Key information hidden under the Reels buttons | Pixel safe zone, fixed boxes for key elements, a thumbnail-size "squint test" |
| Credits wasted on clips that get thrown away | Stills and an animatic approved before any video; versions budgeted; hero shots made first |
| Mistakes discovered after publishing | Audit rounds with 11 simulations and 45 issue patterns |

---

## How it works

```mermaid
flowchart LR
    A[Your idea] --> B[Intake:<br/>up to 8 questions<br/>with defaults]
    B --> C[Brief, story,<br/>two-column script]
    C -->|you approve| D[Audio lock,<br/>visual bible,<br/>characters, locations]
    D --> E[Keyframes and<br/>animatic]
    E -->|approval gate| F[Shot list and<br/>prompt bank]
    F --> G[Plan, edit, color,<br/>sound, QC, publishing]
    G --> H[Audit rounds and<br/>simulations]
    H --> I[Production package]
```

1. **Intake.** The assistant first checks where you are starting from. With no idea yet, it proposes five ideas and builds a logline with you; with a raw idea, it develops a concept card for your approval. Then it restates the idea in one sentence and asks at most eight questions (purpose, platform, length, audience, style, dialogue, your tools, your assets and budget), each with a default. Say "you decide" and it proceeds with the defaults and lists its assumptions.
2. **Build in stages.** Brief, story and script come first for your approval, then the rest of the package in pipeline order.
3. **Audit.** Before delivery it reads the whole package, runs simulations, fixes what it finds and logs every issue with evidence.
4. **Iterate.** Change anything and it updates every dependent section. Send it a generated image or clip and it checks it against that frame's acceptance criterion.

The assistant answers in your language. Prompts for image, video and music generators are always written in English, because the models follow English more precisely.

---

## What you get: the production package

| # | Section | What it contains |
| --- | --- | --- |
| 1 | Creative brief | Goal, audience, message, feeling, tone, format, tools, CTA, success metrics, and the project's non-negotiable rules |
| 2 | Story and structure | Logline, story engine, act table with timecodes, hook, rewatch layers, an ending designed for the platform |
| 3 | Two-column script | Picture and sound side by side, every event timecoded, subtitles |
| 4 | Reference audio and rhythm grid | Audio-lock order, frame-exact grid, key sound points, music prompt |
| 5 | Visual bible | World, style block (three candidates to test), palette, light, texture, constants and variables |
| 6 | Characters | Identity blocks, ageing table, behavior rules, reference sheet |
| 7 | Location and props | Mother plate (ANCHOR), top-down map, key props and what never changes |
| 8 | Frame and safe zone | Pixel safe zone, fixed boxes for key elements, depth staging, squint test |
| 9 | Storyboard, keyframes, animatic | Keyframe table with generations and acceptance criteria, animatic v1 and v2, approval gate |
| 10 | Camera language and shot list | Camera setups, axis and continuity rules, cut table, shot list with status |
| 11 | Prompt bank | Fixed constraints; image, edit and video prompt structures; a usage line and a fallback per shot |
| 12 | Production plan | Dependency order, versions and budget, hours-and-credits log, naming and folders |
| 13 | Dialogue, voice, lip-sync | Line table with diacritics and transliteration, voice design, lip-sync route |
| 14 | Editing and compositing | Track layout, step by step, effect recipes, shortcuts |
| 15 | Upscale, color, grain | Fixed order, grade table, protecting elements from the grade |
| 16 | Sound design and mix | Timecoded sound table, layers, levels, −14 LUFS |
| 17 | Quality control | Five viewing passes, likely-errors table, seam checklist, flash safety |
| 18 | Export and publishing | Export specs, hook A/B test, captions, publishing plan, metrics with decision rules |
| 19 | Ethics and rights | AI label, consent, music rights, honest advertising |
| 20 | Production checklist | A tickable checklist with this film's IDs |

Files and assets are named `FILMxx_<ID>_v<version>.<ext>`, with scene and shot IDs (`SC01_SH03`), characters (`CH01`), locations (`LOC01`), keyframes (`KF_B1`) and dialogue lines (`L4`), so every file can be traced back to the document.

---

## Quick start

The short version is below. **[How to use Tavik](HOW-TO-USE.md)** has the step-by-step setup for each assistant, three ways to copy the files (including on a phone), first messages ready to paste, and a troubleshooting table.

### Claude (Projects)

1. Create a Project.
2. Paste the whole of [`AI_Film_Production_Assistant_Claude_Project_Instructions.md`](instructions/claude-project/AI_Film_Production_Assistant_Claude_Project_Instructions.md) into the Project instructions.
   Or add the file to the Project knowledge and write one line in the instructions: *Follow AI_Film_Production_Assistant_Claude_Project_Instructions.md in the Project knowledge for every request.*
3. Open a chat in the Project and describe your idea.

### ChatGPT (Custom GPT), Gemini (Gem) and other assistants with knowledge files

1. Create a custom assistant.
2. Paste [`AI_Film_Production_Assistant_Short_Instructions.md`](instructions/other-llms/AI_Film_Production_Assistant_Short_Instructions.md) (about 6,700 characters) into its instructions field.
3. Upload [`AI_Film_Production_Standard_Knowledge_File.md`](instructions/other-llms/AI_Film_Production_Standard_Knowledge_File.md) as a knowledge file. It is split into 34 self-contained sections (KB-00 to KB-33) so retrieval finds the right part.
4. Describe your idea.

### API or any chat without custom assistants

Use the Claude Project instructions file as the system prompt, or paste it at the start of the conversation.

### What to type first

Anything from one sentence to a full script works. For example: *"A 30-second reel for a small café: the first coffee of the morning, warm and quiet, for Instagram."* The assistant will confirm the idea, ask what is missing, and start with the brief. No idea yet? Say so, with the genre, length and platform: the assistant proposes five ideas and their risks for AI production. For films longer than about three minutes it adds a concept card, a plot outline and a standard screenplay before the shot plan. If you already have a script or a production document, ask it to **audit** the document first; it will return an issue table with evidence and then a corrected version.

---

## Core rules

The full list has 22 rules. The ones that change results the most:

- **Pipeline order.** Nothing is finalized before the stage before it is approved.
- **Audio before picture.** Shot lengths are fixed by the locked audio.
- **No video before the animatic is approved.** Stills are cheap; video is not.
- **One approved keyframe per clip** (or approved reference sheets, in tools with a reference mode; hero shots always from a keyframe). Never start from a frame taken out of a generated clip; never more than two generations from the mother image.
- **One action per clip.** "Walks in, turns, picks up a cup and speaks" is four shots.
- **Every shot earns its place.** One stated reason per shot, edits of about 3–5 seconds, and only 2–3 motivated camera moves in a short film. Cutting a shot on paper is the cheapest edit.
- **No text inside AI images.** Every image prompt ends with `No text anywhere.`
- **Verbatim blocks.** Style and identity blocks, and every fixed project constraint, repeated word for word in every prompt where they apply.
- **Frame-relative directions.** "Toward the right edge of the frame", never "his left".
- **Whole frames.** Every cut and sound event on a whole frame; beat spacing = fps × 60 ÷ BPM must be a whole number.
- **Phone first.** Emotional moments in medium close-up or close-up, key information inside the safe zone, a story that works with the sound off.
- **A fallback for every shot.** If the tool fails, the plan already says what to do.
- **Honesty.** Real faces and voices only with written consent; no invented products, food or prices for real businesses; the AI label stays on.

---

## Scope levels

| Level | When | What the package covers | Audit rounds |
| --- | --- | --- | --- |
| Quick | A reel or ad up to 20 s, no dialogue | 12 of the 20 sections | 1 |
| Standard | 20–60 s, or short dialogue | All 20 sections at medium depth | 2 |
| Full | Narrative film, film over about 3 minutes, client project, flagship portfolio piece | All 20 sections in full, keyframe table, helper files; for longer films also a concept card, plot outline and screenplay | 3 or more |

---

## The audit loop

Every round: read the whole package → find issues → simulate → fix and update everything that refers to the fix. Each issue is logged with evidence: a number, a quote or a calculation.

| Simulation | What it catches |
| --- | --- |
| Story logic | A promise in the dialogue that the picture breaks |
| Time grid | Fractional lengths; sound events out of sync with their frames |
| Speech timing | Lines that run past their subtitle or a cut |
| Frame geometry | Key elements overlapping or hidden under the platform interface |
| Sightlines | Someone hidden behind something on the top-down map |
| Phone viewer | Weak hook, dead moments, messages lost without sound, frozen frames that should move |
| Maker | Shots with no fallback; references that do not exist yet |
| Prompt consistency | Missing constraints, unfilled placeholders, synonyms instead of verbatim blocks |
| Image generations | Keyframes three or more generations deep |
| Cut list | Gaps, overlaps, angle changes missing from the cut table, subtitles crossing cuts |
| Change tracking | Tables and checklists still describing an old version |

The knowledge file also lists 45 issue patterns: 41 real mistakes from FILM01 and 4 common planning errors, generalized so the assistant can look for them in any project.

---

## The FILM01 sample

**FILM01 "Takhte-nard" (Backgammon).** On his thirtieth birthday, in a traditional Iranian teahouse, a man makes a deal with Death: one game of backgammon on this same day every year; if he wins, he lives one more year. He wins thirty years in a row, and in those thirty years, without once turning around, he loses his whole life. The line that must stay: «سی سال بردی. سی سال باختی.» (*"You won thirty years. You lost thirty years."*)

| | |
| --- | --- |
| Format | 78 s, 9:16, 1080×1920, 24 fps, Persian dialogue, Persian and English subtitles |
| Style | Dutch Golden Age oil painting with chiaroscuro |
| Structure | 17 cuts in 5 camera setups; a 30-second hyperlapse of 30 yearly frames |
| Generation | 15 video clips, 15 keyframe rows, 31 yearly frames, about 185 planned generations |
| Timing | Years of 32 / 24 / 16 frames on a 90 / 120 / 180 BPM clock; 720 frames = exactly 30 s |
| Audit | 6 rounds, 72 issues found, 71 fixed |

| File | What it is |
| --- | --- |
| [Production package](examples/FILM01_takhte-nard/production-package/FILM01_production_package_FA.md) | All 20 sections |
| [Thirty-year frames](examples/FILM01_takhte-nard/production-package/FILM01_thirty_year_frames_FA.md) | The 31 yearly frames: calendar and price-board text, exact frame ranges, Death's window, period, source image, age, notebooks, family at the door |
| [Audit and simulation log](examples/FILM01_takhte-nard/production-package/FILM01_audit_and_simulation_FA.md) | Every round, every issue, its evidence and its fix |
| [Guide audio track](examples/FILM01_takhte-nard/assets/FILM01_GUIDE_temp_track.wav) | 78 s; left channel the clock and heartbeat, right channel a beep on every event |
| [Editor markers](examples/FILM01_takhte-nard/assets/FILM01_markers.csv) | 175 frame-accurate markers |
| [Subtitles](examples/FILM01_takhte-nard/assets/FILM01_subtitles_FA_EN.srt) | Persian and English, including two sound captions for muted viewers |
| [Safe-zone guide](examples/FILM01_takhte-nard/assets/FILM01_safe_zone_guide_1080x1920.png) | The 9:16 frame with the safe zone and key-element boxes |
| [Original scenario](examples/FILM01_takhte-nard/case-study/FILM01_original_scenario_FA.md) | The document written before Tavik |
| [Old vs new](OLD-VS-NEW.md) ([Persian](OLD-VS-NEW.fa.md)) | The full comparison |

The FILM01 documents are in Persian; their generator prompts are in English and can be read on their own.

---

## Repository structure

```text
Tavik/
├── README.md                     English overview (this file)
├── README.fa.md                  Persian overview
├── HOW-TO-USE.md                 Setup, copying and first messages (English)
├── HOW-TO-USE.fa.md              The same in Persian
├── OLD-VS-NEW.md                 Old vs new document for FILM01 (English)
├── OLD-VS-NEW.fa.md              The same in Persian (original)
├── LICENSE                       CC BY 4.0 (the method)
├── CITATION.cff                  How to cite Tavik
├── CHANGELOG.md                  What changed in each version
├── tools/                        Script that rebuilds the knowledge file
├── instructions/
│   ├── claude-project/
│   │   └── AI_Film_Production_Assistant_Claude_Project_Instructions.md
│   └── other-llms/
│       ├── AI_Film_Production_Standard_Knowledge_File.md
│       └── AI_Film_Production_Assistant_Short_Instructions.md
├── source/
│   └── AI_Video_Guide_FA.md      The guide Tavik is built on (Persian)
└── examples/
    └── FILM01_takhte-nard/
        ├── README.md
        ├── LICENSE               CC BY-NC-ND 4.0 (the sample)
        ├── production-package/   Package, 30-year frames, audit log
        ├── assets/               Guide track, markers, subtitles, safe-zone PNG
        └── case-study/           The original scenario
```

---

## FAQ

**Do I need Claude?** No. Tavik works with any assistant that accepts instructions; Claude Projects get the full instructions file, other assistants get the short instructions plus the knowledge file.

**Does the assistant make the video?** No. It writes the plan, the prompts and the specifications. You generate the images, clips and audio in your own tools and edit them.

**Is it only for Persian films?** No. The instructions are in English and the assistant replies in your language. Persian-specific advice (lip-sync, diacritics, right-to-left text in editors) is included because the first film was Persian.

**Which tools does it assume?** None in particular. Nano Banana, Google Flow, ElevenLabs, Suno and CapCut appear as examples; the method does not depend on them. Check features, limits and prices in your own tools.

**Is it overkill for a 15-second reel?** Use the Quick level: 12 sections and one audit round.

**Can it check a script I already have?** Yes. Ask for an audit; you get an issue table with evidence and then a corrected version.

**Has it been tested in every assistant?** Not yet. If something does not work as described, open an issue with the assistant you used and what happened.

**Can I use Tavik for paid client work?** Yes. The method is under CC BY 4.0, which allows commercial use as long as you credit Tavik where you share or publish the method itself.

**Do I have to credit Tavik in the films I make?** No. The films you make with Tavik are yours.

**Can I translate Tavik or build my own version?** Yes, with credit. Say what you changed.

---

## License

Created by **Sepehr Hashemi**. Copyright © 2026 Sepehr Hashemi.

| Part | License | You may |
| --- | --- | --- |
| **The method**: `instructions/`, `source/`, the READMEs, `HOW-TO-USE` | [CC BY 4.0](LICENSE) | Copy, share, translate, adapt and use, also commercially, as long as you credit Tavik, link the license and say if you changed it |
| **The FILM01 sample**: `examples/` and `OLD-VS-NEW` | [CC BY-NC-ND 4.0](examples/FILM01_takhte-nard/LICENSE) | Read, study and share unchanged with credit; no commercial use and no adapted versions, such as making your own version of this film |
| **Films you make with Tavik** | Yours | No credit required |

To credit Tavik, copy this line:

```text
Tavik by Sepehr Hashemi, https://github.com/sepehr-hashemi/Tavik, licensed under CC BY 4.0
```

Use the **Cite this repository** button on the repository page for academic formats.

Product names such as Claude, ChatGPT, Gemini, Nano Banana, Google Flow, Veo, Kling, Seedance, Sora, Runway, Grok, Suno, ElevenLabs, CapCut, Google Sheets, Notion and Airtable belong to their owners. They are mentioned only as examples of tools; Tavik is not affiliated with or endorsed by any of them.
