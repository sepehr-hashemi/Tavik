# Tavik

**AI models have no memory. Tavik gives them one.**

[فارسی](README.fa.md)

Tavik is a production standard for AI filmmaking. Image and video models forget everything between clips: the face, the light, where the door was. With Tavik, every image is made from a fixed mother image, every clip starts from an approved keyframe, and every prompt repeats the same identity and style blocks word for word.

A principled way to make films with AI image, video, voice and music tools, written so that an LLM can run it. Give the instructions to Claude, ChatGPT, Gemini or another assistant; it takes your idea, asks the questions that matter, and returns a complete production package you can follow step by step, with no guessing.

The standard comes from Sepehr Hashemi's guide «راهنمای جامع ساخت ویدیو با هوش مصنوعی» (*A Complete Guide to Making Video with AI*) and from the production of **FILM01 "Takhte-nard"** (Backgammon), a 78-second short whose production package went through six audit rounds: 72 issues found, 71 fixed before a single clip was generated. The whole FILM01 package is included as a sample output.

## Why this exists

Most of the quality of an AI video is decided before anyone presses Generate. Image and video models have no memory and re-guess faces, light and layout in every clip. This standard narrows that guessing with:

- a fixed pipeline: brief → story → script → audio lock → visual bible → keyframes → animatic → shot list → video → edit → color → sound → QC → export;
- one approved keyframe per clip, a two-generation limit from each mother image, and no chains of last frames;
- one action per clip, no text inside generated images, identity and style blocks repeated word for word;
- frame-accurate timing (every cut and sound event on a whole frame, tempos that divide into whole frames);
- a phone-first frame with pixel safe zones, and a story that works with the sound off;
- a list of scenes AI usually breaks, with safer alternatives;
- an audit loop with eleven simulations and 41 issue patterns taken from real production mistakes.

## What's in the repository

| Path | What it is |
| --- | --- |
| [`instructions/claude-project/`](instructions/claude-project/) | Full system instructions for a **Claude Project**, sectioned with XML tags |
| [`instructions/other-llms/AI_Film_Production_Standard_Knowledge_File.md`](instructions/other-llms/AI_Film_Production_Standard_Knowledge_File.md) | The same standard as a **knowledge file** for retrieval, split into 34 self-contained sections (KB-00 to KB-33) |
| [`instructions/other-llms/AI_Film_Production_Assistant_Short_Instructions.md`](instructions/other-llms/AI_Film_Production_Assistant_Short_Instructions.md) | Short instructions (about 5,300 characters) that go with the knowledge file |
| [`source/AI_Video_Guide_FA.md`](source/AI_Video_Guide_FA.md) | The original guide the standard is built on (Persian) |
| [`examples/FILM01_takhte-nard/`](examples/FILM01_takhte-nard/) | Sample output: the full FILM01 production package, helper assets and a before/after case study (Persian, with English prompts) |

## How to use it

**Claude (Projects)**
1. Create a Project.
2. Paste the whole of `AI_Film_Production_Assistant_Claude_Project_Instructions.md` into the Project instructions, or add it to the Project knowledge and write one line in the instructions: *Follow AI_Film_Production_Assistant_Claude_Project_Instructions.md in the Project knowledge for every request.*
3. Start a chat with your idea.

**Custom GPT, Gemini Gem, NotebookLM or any assistant with file retrieval**
1. Paste `AI_Film_Production_Assistant_Short_Instructions.md` into the instructions field.
2. Upload `AI_Film_Production_Standard_Knowledge_File.md` as a knowledge file.
3. Start a chat with your idea.

The assistant replies in your language. Prompts for image, video and music generators are always written in English.

**What you get:** a 20-section production package (brief, story, two-column script, reference audio and rhythm grid, visual bible, characters, locations, frame and safe zone, keyframes and animatic, camera language and shot list, prompt bank, production plan and budget, dialogue and lip-sync, editing, upscale and color, sound and mix, QC, export and publishing, ethics, checklist), followed by an audit log. A Quick level covers short reels; Standard and Full levels cover longer and narrative work. The assistant can also audit a script or production document you already have.

## The FILM01 sample

| Folder | Contents |
| --- | --- |
| `production-package/` | The production package (20 sections), the 31-year frame table, and the audit log of all six rounds |
| `assets/` | A 78-second guide audio track (left channel rhythm, right channel a beep on every event), 175 frame-accurate editor markers, bilingual subtitles (SRT) and the 9:16 safe-zone guide image |
| `case-study/` | The original scenario written before the standard, and a document comparing the two |

FILM01 is in Persian. Its generator prompts are in English and can be read on their own.

## Notes

- Tool names (Nano Banana, Google Flow, ElevenLabs, Suno, CapCut) are examples; tools change every few months, the principles do not. Check features, limits and prices in your own tools.
- The instruction files have not yet been tested inside every assistant listed above. If something does not work as described, open an issue.
- No license has been chosen yet, so all rights are reserved by the author until one is added.

Author: Sepehr Hashemi
