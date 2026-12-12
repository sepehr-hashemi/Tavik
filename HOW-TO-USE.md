# How to use Tavik

[فارسی](HOW-TO-USE.fa.md) · [Back to Tavik](README.md) · [Old vs new](OLD-VS-NEW.md) · [Sample package](examples/FILM01_takhte-nard/)

This page gets you from zero to your first production package in about five minutes. You copy one or two files into your assistant, type your idea, and the assistant does the rest.

---

## Contents

- [1. Pick your assistant](#1-pick-your-assistant)
- [2. Copy a file from GitHub (three ways)](#2-copy-a-file-from-github-three-ways)
- [3. Set up your assistant](#3-set-up-your-assistant)
- [4. What to type](#4-what-to-type)
- [5. Working through the package](#5-working-through-the-package)
- [6. See it working: the FILM01 sample](#6-see-it-working-the-film01-sample)
- [7. Troubleshooting](#7-troubleshooting)
- [8. License and credit](#8-license-and-credit)

---

## 1. Pick your assistant

| You use | Copy this | Into | Size |
| --- | --- | --- | --- |
| Claude (Projects) | [Claude Project instructions](instructions/claude-project/AI_Film_Production_Assistant_Claude_Project_Instructions.md) | The project's instructions | about 51,000 characters |
| ChatGPT (custom GPT or project), Gemini (Gem), or any assistant with a short instructions field and file uploads | [Short instructions](instructions/other-llms/AI_Film_Production_Assistant_Short_Instructions.md) **and** [Knowledge file](instructions/other-llms/AI_Film_Production_Standard_Knowledge_File.md) | Instructions field (short file) and knowledge or files (knowledge file) | about 6,700 and 62,000 characters |
| An API, or a normal chat with no custom assistant | [Claude Project instructions](instructions/claude-project/AI_Film_Production_Assistant_Claude_Project_Instructions.md) | The system prompt, or the first message | about 51,000 characters |

The short instructions fit under the 8,000-character limit that ChatGPT custom GPTs have. They tell the assistant to look up the details in the knowledge file, which is split into 34 numbered sections (KB-00 to KB-33) so that file search finds the right part.

---

## 2. Copy a file from GitHub (three ways)

**A. The copy button (fastest).** Open the file on GitHub. Above the text, on the right, there is a **Copy raw file** button (two overlapping squares). Click it, then paste into your assistant. Next to it, **Download raw file** saves the file to your computer.

**B. The raw link (works on phones).** Open the raw version, select all, copy:

| File | Raw link (plain text) |
| --- | --- |
| Claude Project instructions | [open raw](https://raw.githubusercontent.com/sepehr-hashemi/Tavik/main/instructions/claude-project/AI_Film_Production_Assistant_Claude_Project_Instructions.md) |
| Short instructions | [open raw](https://raw.githubusercontent.com/sepehr-hashemi/Tavik/main/instructions/other-llms/AI_Film_Production_Assistant_Short_Instructions.md) |
| Knowledge file | [open raw](https://raw.githubusercontent.com/sepehr-hashemi/Tavik/main/instructions/other-llms/AI_Film_Production_Standard_Knowledge_File.md) |

On a computer: Ctrl+A then Ctrl+C (Cmd+A, Cmd+C on a Mac). On a phone: long-press the text, choose Select all, then Copy.

**C. Download everything.** [Download the whole repository as a ZIP](https://github.com/sepehr-hashemi/Tavik/archive/refs/heads/main.zip), or use the green **Code** button on the main page and choose **Download ZIP**. Versioned downloads, when published, are on the [Releases](https://github.com/sepehr-hashemi/Tavik/releases) page.

Copy the whole file, from the first line to the last. A cut-off file gives a cut-off assistant.

---

## 3. Set up your assistant

### Claude (Projects)

1. In Claude, open **Projects** and create a new project. Name it, for example, *Tavik*.
2. Open the project's instructions and paste the whole [Claude Project instructions](instructions/claude-project/AI_Film_Production_Assistant_Claude_Project_Instructions.md) file. Save.
3. Start a chat inside the project and type your idea (see [section 4](#4-what-to-type)).

If you prefer to keep the instructions box short, upload the file to the project's files (project knowledge) instead, and put this one line in the instructions:

```text
Follow AI_Film_Production_Assistant_Claude_Project_Instructions.md in the project knowledge for every request.
```

### ChatGPT (custom GPT)

1. Create a new GPT and open its **Configure** tab.
2. Paste the [short instructions](instructions/other-llms/AI_Film_Production_Assistant_Short_Instructions.md) into **Instructions**.
3. Under **Knowledge**, upload the [knowledge file](instructions/other-llms/AI_Film_Production_Standard_Knowledge_File.md).
4. Save the GPT and start a chat with it.

A ChatGPT **project** works the same way: short instructions in the project instructions, the knowledge file in the project files.

### Gemini (Gem)

1. Open the Gem manager and create a new Gem.
2. Paste the [short instructions](instructions/other-llms/AI_Film_Production_Assistant_Short_Instructions.md) into its instructions.
3. Add the [knowledge file](instructions/other-llms/AI_Film_Production_Standard_Knowledge_File.md) as a file in the Gem's knowledge.
4. Save and start a chat.

### Any other assistant (custom agents, spaces, workspaces)

Use the same pair: the short instructions where the assistant's instructions go, the knowledge file where its files go. If it has a large instructions field and no file upload, paste the Claude Project instructions there instead.

### A normal chat with no setup

Paste the whole Claude Project instructions file as your first message and add one line at the end: `Use these instructions for the rest of this conversation.` Then send your idea in the next message. This works, but a project or custom assistant keeps the instructions for every chat and is more reliable in long conversations.

### API

Put the Claude Project instructions file in the system prompt. A minimal Python example with the Anthropic SDK:

```python
import anthropic, pathlib

system = pathlib.Path(
    "instructions/claude-project/AI_Film_Production_Assistant_Claude_Project_Instructions.md"
).read_text(encoding="utf-8")

client = anthropic.Anthropic()
reply = client.messages.create(
    model="YOUR_MODEL",
    max_tokens=16000,
    system=system,
    messages=[{"role": "user", "content": "A 30-second reel for a small cafe: the first coffee of the morning."}],
)
print(reply.content[0].text)
```

Any other API works the same way: the file goes into the system or developer message.

---

## 4. What to type

Every box below has a copy button on GitHub (top right of the box). Replace the parts in square brackets.

**Start a new film**

```text
I want to make a film. My idea: [one to five sentences].
Platform: [Instagram Reels / YouTube Shorts / TikTok / other]. Length: [seconds].
Start with the intake questions.
```

**No idea yet**

```text
I want to make a [genre] film of about [length] for [platform], but I have no idea yet. Suggest five ideas with their risks for AI production.
```

**Let the assistant decide the details**

```text
You decide everything I have not specified. Use the defaults and list your assumptions.
```

**Choose how deep to go** (Quick: up to 20 s, no dialogue; Standard: 20–60 s or short dialogue; Full: narrative film, a film over about 3 minutes, or client work)

```text
Use the [Quick / Standard / Full] level.
```

**Check a script or production document you already have** (attach it or paste it)

```text
Audit this document against the Tavik rules. First give me the issue table with evidence, then the corrected version.
```

**Check something you generated** (attach the image or clip)

```text
This is my result for [KF_B1 / SH03 / ...]. Check it against its acceptance criterion and tell me: keep it, fix it with an edit prompt, or regenerate it.
```

**Change something**

```text
Change: [the film is now 45 seconds / the café is in Tehran / no dialogue]. Update every section that depends on it.
```

You can write in any language. The assistant answers in your language and always writes the prompts for image, video and music generators in English.

---

## 5. Working through the package

1. **Intake.** The assistant checks where you are starting from (no idea, a raw idea or a finished one), restates the idea in one sentence and asks up to eight questions, each with a default. With no idea yet, it first proposes five ideas and builds the logline with you.
2. **Brief, story, script.** It shows you these first. Approve them or ask for changes. For films over about three minutes it goes one step at a time: concept card, plot outline, screenplay, then the two-column script.
3. **The rest of the package,** in pipeline order: reference audio and rhythm grid, visual bible, characters, location, frame and safe zone, keyframes and animatic, shot list, prompt bank, plan and budget, dialogue, editing, color, sound, quality control, publishing, ethics, checklist.
4. **Audit.** Before it hands over the package, it reads it end to end, runs simulations and fixes what it finds. The log comes with the package.
5. **Make the film.** Follow the production plan in section 12. Generate stills first, approve the animatic, then generate video. Bring results back to the chat to check them.

If an answer stops in the middle, type `Continue from section [number].`

---

## 6. See it working: the FILM01 sample

FILM01 "Takhte-nard" is a 78-second film whose package was made with Tavik. Read it in this order:

| # | Read | Why | Time |
| --- | --- | --- | --- |
| 1 | [Old vs new](OLD-VS-NEW.md) ([Persian](OLD-VS-NEW.fa.md)) | The same film planned without the method and with it: what changed and why it matters | 10 min |
| 2 | [FILM01 overview](examples/FILM01_takhte-nard/) | The film at a glance and what each file is for | 3 min |
| 3 | [Production package](examples/FILM01_takhte-nard/production-package/FILM01_production_package_FA.md) | All 20 sections of a Full-level package | as long as you like |
| 4 | [Audit and simulation log](examples/FILM01_takhte-nard/production-package/FILM01_audit_and_simulation_FA.md) | 72 issues, the evidence for each, and the fix | 15 min |
| 5 | [Assets](examples/FILM01_takhte-nard/assets/) | Guide track, editor markers, subtitles, safe-zone PNG | — |

The FILM01 package is in Persian; its generator prompts are in English and can be read on their own.

---

## 7. Troubleshooting

| What happens | What to do |
| --- | --- |
| The assistant skips the questions and writes a script straight away | Type `Follow the intake first.` |
| It writes the whole package at once with no approval stop | Type `Stop after the brief, story and script and wait for my approval.` |
| It writes image or video prompts in Persian or another language | Type `Prompts for generators must be in English.` |
| A custom GPT or Gem seems to ignore a detail | Name the section: `Use KB-25 (timecode, frames and tempo) for this.` The section map is at the top of the knowledge file, in KB-00 |
| The answer is cut off | Type `Continue from section [number].` |
| Paste is refused because the instructions field is too short | Use the short instructions plus the knowledge file instead of the full file |
| Something else does not work as described | [Open an issue](https://github.com/sepehr-hashemi/Tavik/issues) with the assistant you used and what happened |

---

## 8. License and credit

- **The method** (instructions, knowledge file, guide, these pages) is under [CC BY 4.0](LICENSE): you may copy, translate, adapt and use it, also commercially, as long as you credit it.
- **The FILM01 sample** (`examples/` and the old-vs-new comparison) is under [CC BY-NC-ND 4.0](examples/FILM01_takhte-nard/LICENSE): read it, learn from it and share it unchanged with credit, but do not use it commercially or make your own version of this film.
- **The films you make with Tavik are yours.** No credit is required in them.

To credit Tavik, copy this line:

```text
Tavik by Sepehr Hashemi, https://github.com/sepehr-hashemi/Tavik, licensed under CC BY 4.0
```

Details in the [README](README.md#license).
