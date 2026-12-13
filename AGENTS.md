# AGENTS.md

Personal algorithm-practice repo: no package manifests, build scripts, CI, linters, or test runner. Every solution is a standalone file. Do not add scaffolding (package.json, go.mod, CMake, test dirs) unless the user asks.

## Ask, never infer

- Start every session with one `question` batch of two short questions: **Algorithm** or **LeetCode**?, and which language? Options are bare labels (`LeetCode`, `Algorithm`, `C++ (Recommended)`); leave each `description` empty and put context in the question text.
- Before creating a problem dir, a solution file, or committing, confirm the exact choice: mode, problem number, language, what to keep or delete. Never skip or pick a number because the repo state implies it, and never carry a preference over from the previous problem.
- The user writes the solutions. Never hand over a full solution before they attempt it; hints or review only when asked.
- Implicit "next problem" rules below are only a proposal — the user still has to confirm the number.

## Language rotation

- Rotation: `C++ → Python → Java → JavaScript → C# → Dart → Go` → back to C++.
- Recommend the successor of the *previous LeetCode problem's* language, derived fresh each time from the highest `LeetCode/Q%04d/` and its `Kie.*` extension (not from this file). A redo or a substituted language resets the rotation position to the language actually used.
- The `dart` executable is **not** installed. If Dart is recommended or chosen, say so before writing the file (write it, don't run it) instead of switching silently.

## Layout

- `LeetCode/Q0001/` … `Q0091/`: zero-padded 4-digit dirs with `README.md` and one `Kie.<ext>`. A redo adds a second language to the same dir (e.g. `Q0001/Kie.cpp` + `Kie.py`) instead of a new dir.
- Filename is `Kie.<ext>` with a capital `K` (Q0089 was once committed as `kie.dart`).
- `Algorithm/<Topic>/`: standalone implementations with descriptive filenames; see `Algorithm/README.md` for intent. Existing topics: `AVL Tree`, `BlackWhiteChess`, `Dijskstra`, `Heap`, `Prim's MST`, `Queue`, `Sort Algorithm` (note the typo in `Dijskstra`).

## LeetCode workflow

- Query the statement from LeetCode GraphQL (the HTML page is not usable raw); slug is the kebab-case title:
  ```bash
  curl -s https://leetcode.com/graphql -H 'Content-Type: application/json' \
    -H 'Referer: https://leetcode.com/problems/two-sum/' \
    -d '{"query":"query($t:String!){question(titleSlug:$t){questionFrontendId title content difficulty codeSnippets{langSlug code} metaData}}","variables":{"t":"two-sum"}}'
  ```
  `content` is HTML: strip the tags and keep the text. Do not invent missing details.
- `README.md` follows `LeetCode/Q0001/README.md`: `# <number>. <Title>`, full description, fenced examples, constraints when available. Older READMEs are raw scraped copies (HTML tags, BOM) — copy the format, not the artifacts.
- Starter = the LeetCode signature (from `codeSnippets`) plus a runnable sample `main`, matching existing files:
  - Java: `public class Kie` with `main` + non-public `class Solution` (all 17 Java files do this); the stub must `return` something to compile.
  - C#: `namespace Kie`, class `Kie` with `static void Main`, class `Solution`.
  - Go: `package main`, solution func, `main`.
  - Others: `Solution` class/func plus a small `main`; C++ keeps the signature parameter types as LeetCode gives them (e.g. `std::vector<int>&`).
- 15 older dirs (Q4, 9, 14, … Q75) still carry legacy `index.html` / `style.css`; never add them to new work.

## Algorithm workflow

- Pick a well-known exercise on a common topic (or the one the user names) and state problem + constraints, without the solution.
- Reuse an existing topic dir when it fits, else create a descriptive one.
- Tests/harnesses go in `/tmp/opencode/<topic>/` and are run there. Never leave them in the repo.

## Running solutions

From the repo root; build outside the repo (`/tmp/opencode` is the sanctioned temp dir):

```bash
g++ -std=c++20 -O2 -o /tmp/opencode/kie LeetCode/Q0091/Kie.cpp && /tmp/opencode/kie
python3 LeetCode/Q0085/Kie.py
javac -d /tmp/opencode/out LeetCode/Q0086/Kie.java && java -cp /tmp/opencode/out Kie
node LeetCode/Q0087/Kie.js
dotnet run LeetCode/Q0088/Kie.cs   # .NET 10 file-based app; needs the file path
go run LeetCode/Q0090/Kie.go       # single file, works without a module or go.mod
```

Run the sample before declaring work done. Some old files print nothing or have no `main` (e.g. `Q0086/Kie.java`) — do not repair them unless asked.

## Commits

- Never commit generated artifacts: `__pycache__/`, `*.pyc`, `*.class`, `bin/`, `obj/`, compiled binaries, editor/OS caches. Run `git status --short` first and clean up; only sources, `README.md`, and `.gitignore`/`AGENTS.md` edits belong in a commit.
- Message style follows history: `[ADD] Q90`, `[UPDATE] Rename Q89 solution file, …`.
- Do not push, and do not commit, unless the user asks.
