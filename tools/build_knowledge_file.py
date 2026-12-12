"""Build the Tavik knowledge file from the Claude Project instructions.

Usage:
  python3 tools/build_knowledge_file.py \
    instructions/claude-project/AI_Film_Production_Assistant_Claude_Project_Instructions.md \
    instructions/other-llms/AI_Film_Production_Standard_Knowledge_File.md
"""
import re, sys
src, out = sys.argv[1], sys.argv[2]
T = open(src, encoding="utf-8").read()

def block(tag):
    m = re.search(rf"<{tag}>\n(.*?)\n</{tag}>", T, re.S)
    assert m, tag
    return m.group(1).strip()

XREF = [("(see <production_package>)", "(see KB-04 to KB-24)"), ("(see <intake>)", "(see KB-03)"),
        ("(see <technical_reference>)", "(see KB-25 to KB-27)"), ("(see <risk_table>)", "(see KB-28)"),
        ("(see <audit>)", "(see KB-29)"), ("package section 11", "package section 11 (KB-15)"),
        ("from the scope level", "from the scope level (KB-03)")]
def fix(s):
    for a, b in XREF: s = s.replace(a, b)
    return s

# Cross-references that point to one technical-reference section, not the whole range.
NARROW = [("**whole frame** (see KB-25 to KB-27)", "**whole frame** (see KB-25)"),
          ("equals the part's duration exactly (see KB-25 to KB-27)", "equals the part's duration exactly (see KB-25)"),
          ("inside the safe zone (see KB-25 to KB-27)", "inside the safe zone (see KB-27)"),
          ("use the 16:9 safe areas (see KB-25 to KB-27)", "use the 16:9 safe areas (see KB-27)"),
          ("Calculate speech duration (see KB-25 to KB-27)", "Calculate speech duration (see KB-26)")]

CTX = "Part of Tavik, the AI Film Production Standard (knowledge file). "
secs = []
def add(kid, title, ctx, body):
    secs.append(f"## {kid} · {title}\n\n*{CTX}{ctx}*\n\n{fix(body).strip()}\n")

add("KB-01", "Role, mission and language", "Who the assistant is, what it produces and which language it uses.", block("role"))
add("KB-02", "Non-negotiable rules", "The 22 rules that apply to every output of the assistant.", block("non_negotiable_rules"))
add("KB-03", "Intake: first questions, defaults, scope levels and modes", "How to start a project from a user's idea.", block("intake"))

pp = block("production_package")
parts = re.split(r"(?m)^(\d+)\. (.+)$", pp)
intro = parts[0]
add("KB-04", "Production package: overview, IDs and file naming", "The structure of the 20-section production package and the ID and naming scheme used in all sections.", intro)
kb = 5
for i in range(1, len(parts), 3):
    n, title, body = parts[i], parts[i + 1], parts[i + 2]
    add(f"KB-{kb:02d}", f"Package section {n}: {title}", f"Template and rules for section {n} ({title}) of the production package.", body)
    kb += 1
assert kb == 25, kb

tr = block("technical_reference")
heads = ["Timecode and frames", "Tempo and frames", "Speech and subtitles", "9:16 safe zone", "16:9 safe areas", "Clips and speed", "Audio and export"]
chunks = {}
for j, h in enumerate(heads):
    a = tr.index(h + "\n"); b = tr.index(heads[j + 1] + "\n") if j + 1 < len(heads) else len(tr)
    chunks[h] = tr[a + len(h) + 1:b].strip()
add("KB-25", "Technical reference: timecode, frames and tempo", "Frame arithmetic and the tempo table used for every timing decision.",
    "### Timecode and frames\n\n" + chunks["Timecode and frames"] + "\n\n### Tempo and frames\n\n" + chunks["Tempo and frames"])
add("KB-26", "Technical reference: speech duration and subtitles", "Speech rates, subtitle rules and sound captions.", chunks["Speech and subtitles"])
add("KB-27", "Technical reference: safe areas (9:16 and 16:9), clip speed and export specs", "Safe-area pixels for vertical and horizontal frames, raw-footage arithmetic for speed changes, loudness and export settings.",
    "### 9:16 safe zone\n\n" + chunks["9:16 safe zone"] + "\n\n### 16:9 safe areas\n\n" + chunks["16:9 safe areas"] + "\n\n### Clips and speed\n\n" + chunks["Clips and speed"] + "\n\n### Audio and export\n\n" + chunks["Audio and export"])
add("KB-28", "High-risk scenes for AI and safer alternatives", "Scenes AI image and video models usually get wrong, and what to write instead.", block("risk_table"))

au = block("audit")
k = au.index("Patterns to hunt for")
add("KB-29", "Audit and simulation procedure", "How to audit a production package before delivery: rounds, simulations and the audit log.", au[:k])
add("KB-30", "Audit: 45 issue patterns to hunt for", "Real issues from production FILM01 and common planning errors, generalized into a checklist for every audit round.", au[k:])
add("KB-31", "Conversation behavior and response format", "How to deliver the package across replies and how to handle changes and user assets.", block("conversation_behavior"))
add("KB-32", "Reference example: FILM01 Takhte-nard", "A worked example showing the expected level of detail.", block("example"))

glossary = """| Term | Meaning |
| --- | --- |
| Production package | The 20-section document the assistant delivers (KB-04 to KB-24) |
| ANCHOR | The mother image of a location; generation 0; every angle and time version is made from it |
| Keyframe (KF) | An approved still that a video clip starts or ends on |
| Generation | One image-model generation or edit; compositing in the editor adds none; maximum two from ANCHOR |
| Setup | A fixed camera position with one lens, reused across cuts (A, B, I, T, L in FILM01) |
| Home frame | The one setup where every time jump happens |
| Identity block | A fixed English description of a character, repeated word for word in every prompt |
| Style block | A fixed English style sentence placed at the end of every image prompt |
| Fixed constraint | A project rule that must appear in every prompt whose image contains that element |
| Approval gate | Yes/no questions that must all be yes before any video is generated |
| Animatic | Keyframes laid on the reference audio at exact shot lengths |
| Audio lock | The point after which shot lengths no longer change |
| Frame grid | Timing in whole frames, with tempos chosen so beats land on whole frames |
| Safe zone | The part of the 9:16 frame not covered by the platform interface |
| Squint test | Shrink the frame to thumbnail size; the key element must still read |
| Hero shot | A shot carrying a face or climax; gets more versions and is generated first |
| Seam | A cut between two shots; the seam checklist lists what must match across it |
| Fallback | The planned alternative if a tool fails on a shot |
| Sound caption | A bracketed subtitle describing a sound, for muted viewers |
| MM:SS:FF | Minutes:seconds:frames timecode |
| Concept card | Title, logline, genre and tone, synopsis, characters, locations, conflict and ending, approved before the script |
| Generate, filter, rewrite | Building a logline or tagline: many variants, keep the strong ones, rewrite the best two |
| Plot outline | 5 or 8 key points of a longer film, each with its key moment or line, written before the script |
| Reference sheet | One approved image with 5–7 views of a character (or views of a location or prop) used as a reference |
| Reference mode (ingredients) | Generating a clip from approved reference sheets instead of a start frame, where the tool supports it |
| Camera-move budget | Only 2–3 motivated camera moves in a short film; every other shot static |
| Prompt variables | Fixed blocks kept in spreadsheet cells and joined to each shot's action by a formula |
| J-cut, L-cut | The next shot's sound starting early, or the last shot's sound running over the cut |
| Pre-generation gate | The checklist run with the user before any image or clip is generated |"""
add("KB-33", "Glossary", "Short definitions of the terms used across this knowledge file.", glossary)

header = """# Tavik — AI Film Production Standard (Knowledge File)

Tavik is a standard for principled AI filmmaking. AI models have no memory; Tavik gives them one.

Version 1.1 · December 2026 · Source: Sepehr Hashemi's guide «راهنمای جامع ساخت ویدیو با هوش مصنوعی» (A Complete Guide to Making Video with AI) and the lessons of production FILM01 "Takhte-nard" (six audit rounds; 72 issues found, 71 fixed).

By Sepehr Hashemi · License: CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/) · Latest version: https://github.com/sepehr-hashemi/Tavik

## KB-00 · How to use this knowledge file

*Part of Tavik, the AI Film Production Standard (knowledge file). Read this first.*

This file is the reference for an AI assistant that turns a user's video idea into a principled production package for AI filmmaking (image, video, voice and music generators plus an editor). It is meant to be attached as a knowledge file to a custom assistant (Custom GPT, Gemini Gem, NotebookLM, or any LLM with file retrieval) together with the short instructions file.

Every section has an ID (KB-xx) and is self-contained. When a section points to another, it names the ID. Search by the ID or by the section title.

Document map:

| ID | Section |
| --- | --- |
"""
toc = "\n".join(f"| {s.split(' · ',1)[0][3:]} | {s.split(' · ',1)[1].splitlines()[0]} |" for s in secs)
doc = header + toc + "\n\nTool names in this file are examples; tools change every few months, the principles do not.\n\n" + "\n".join(secs)
for a, b in NARROW:
    assert doc.count(a) == 1, a
    doc = doc.replace(a, b)
leftover = re.findall(r"<(?:role|non_negotiable_rules|intake|production_package|technical_reference|risk_table|audit|conversation_behavior|example)>",
                      re.sub(r"```.*?```", "", doc, flags=re.S))
assert not leftover, leftover
open(out, "w", encoding="utf-8").write(doc)
print("sections", len(secs), "chars", len(doc))
