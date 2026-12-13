# AGENTS.md

Personal algorithm-practice repo: no package manifests, build scripts, CI, linters, or test runner. Every solution is a standalone file. Do not add scaffolding (package.json, go.mod, CMake, test dirs) unless the user asks.

## Session start (required)

Ask the user, in one `question` batch:

1. Practice **Algorithm** or **LeetCode**?
2. Which language? Offer the seven in rotation order, with the recommended one first and labelled "(Recommended)":
   `C++ → Python → Java → JavaScript → C# → Dart → Go` (then wraps to C++).

Question style the user prefers: one batch, two short questions, options are bare labels only (`LeetCode`, `Algorithm`, `C++ (Recommended)`, …) — leave each option's `description` empty, put any needed context in the question text instead.

The recommended language is the successor of the language used for the previous LeetCode problem. Derive it every time instead of trusting this file: read the highest-numbered `LeetCode/Q%04d/` and the extension of its `Kie.*` file. Example: Q0090 → `Kie.go` → Go, so the next default is C++. If the user redoes an older problem, the language used in that session becomes the new rotation position. If the user substitutes a language, the rotation continues from the language actually used.

Dart is in the rotation but the `dart` executable is **not** installed in this container. When the recommendation or choice is Dart, say so before writing the file (it can be written, not run) instead of silently switching.

The user writes the solutions. Never hand over a full solution before they attempt it; give hints or review only when asked.

## Layout

- `LeetCode/Q0001/` … `Q0090/`: zero-padded 4-digit dirs, each `README.md` + exactly one `Kie.<ext>` (Q1–Q90); add a second language only when the user asks to redo a problem.
- Filename is `Kie.<ext>` with a capital `K` — Q0089 was committed as `kie.dart` and later renamed.
- `Algorithm/<Topic>/`: standalone implementations with descriptive filenames; `Algorithm/README.md` lists intentions, not rules.

## LeetCode workflow

- Ask the mode: **next problem**, **today's daily challenge**, or **a specified problem** (number, title, link).
- Next problem = highest `LeetCode/Q%04d/` + 1.
- Fetch the statement from LeetCode; do not invent missing details.
- `README.md` follows `LeetCode/Q0001/README.md`: `# <number>. <Title>`, full description, fenced examples, constraints when available. Older READMEs are raw scraped copies (HTML tags, BOM), so copy the format, not the artifacts.
- Starter file = the LeetCode signature plus a runnable sample `main`, matching existing files:
  - Java: `public class Kie` + non-public `class Solution` (all 17 files do this).
  - C#: `namespace Kie`, class `Kie` with `static void Main`, class `Solution`.
  - Go: `package main`, solution func, `main`.
  - Others: `Solution` class/func plus a small `main`.
- 15 older dirs carry legacy `index.html` / `style.css`; never add them for new work.

## Algorithm workflow

- Pick a well-known exercise on a common topic (or the one the user names) and state problem + constraints without the solution.
- Reuse an existing topic dir when it fits (`AVL Tree`, `BlackWhiteChess`, `Dijskstra`, `Heap`, `Prim's MST`, `Queue`, `Sort Algorithm`), else create a descriptive one.
- When the user is done, write tests/harnesses to `/tmp/opencode/<topic>/` and run them there. Never leave them in the repo.

## Running solutions

From the repo root, build outside the repo:

```bash
g++ -std=c++20 -O2 -o /tmp/opencode/kie LeetCode/Q0084/Kie.cpp && /tmp/opencode/kie
python3 LeetCode/Q0085/Kie.py
javac -d /tmp/opencode/out LeetCode/Q0086/Kie.java && java -cp /tmp/opencode/out Kie
node LeetCode/Q0087/Kie.js
dotnet run LeetCode/Q0088/Kie.cs   # .NET 10 file-based app; needs the file path
go run LeetCode/Q0090/Kie.go       # single file, works without a module
```

Run the sample before declaring work done. Some old files have no sample output or no `main` (e.g. `Q0086/Kie.java` prints nothing) — do not repair them unless asked.

## Commits

Never commit generated artifacts. Before staging or committing anything, delete the junk and make sure it is ignored: `__pycache__/`, `*.pyc`, `*.class`, `bin/`, `obj/`, compiled binaries, editor/OS caches. Run `git status --short` first and clean it up; only solution sources, `README.md`, and `.gitignore`/`AGENTS.md` edits belong in a commit.
