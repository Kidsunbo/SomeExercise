# AGENTS.md

Personal algorithm-practice repository. There are no package manifests, build scripts, CI, linters, or test runner. Every solution is a standalone file; do not add project scaffolding unless the user asks.

## Start of every session (required)

Before doing any work, ask the user:

1. Do you want to practice **Algorithm** or **LeetCode**?
2. Which language: **C++**, **Python**, **Java**, **JavaScript**, **C#**, **Dart**, or **Go**?

Then follow the matching workflow below. The user wants to write the solution themselves: do not provide a full solution before they attempt it. Give hints or review only when asked.

## Layout

- `LeetCode/Q0001/` ...: zero-padded 4-digit problem directories, each with `README.md` and one or more `Kie.<ext>` solution files.
- New solution filenames: `Kie.cpp`, `Kie.py`, `Kie.java`, `Kie.js`, `Kie.cs`, `Kie.dart`, `Kie.go`. Multiple languages may coexist in the same problem directory.
- `Algorithm/<Topic>/`: standalone algorithm implementations with descriptive filenames. Existing topics include `AVL Tree`, `BlackWhiteChess`, `Dijskstra`, `Heap`, `Prim's MST`, `Queue`, and `Sort Algorithm`.

## LeetCode workflow

- After the user chooses LeetCode, ask which mode they want: **the next problem**, **today's daily challenge**, or **a specified problem** (number, title, or link).
- For the next problem, use the number after the highest existing `LeetCode/Q%04d/` directory.
- Fetch the chosen problem from LeetCode.
- Write the statement to `LeetCode/Q%04d/README.md`, following the format of `LeetCode/Q0001/README.md`: `# <number>. <Title>`, the full description, fenced examples, and constraints when available. Do not invent missing details.
- Create only the chosen language's starter file. Include the LeetCode signature plus a runnable `main` with one sample invocation, matching existing files:
  - Java: `public class Kie` and a non-public `Solution` in `Kie.java`.
  - C#: `namespace Kie`, a `Kie` class with `Main`, and a `Solution` class.
  - Go: `package main`, the solution function, and `main`.
  - Other languages: `Solution` class/function plus a small `main`.
- Do not add the legacy browser demo files (`index.html`, `style.css`) for new work; those belong to older JavaScript solutions only.

## Algorithm workflow

- Choose a well-known exercise on a common topic, or use the exercise the user specifies. State the problem and constraints without giving the solution.
- Put the implementation in `Algorithm/<Topic>/`. Reuse an existing topic folder when it fits; otherwise create a descriptive one.
- After the user finishes, generate and run test cases. Keep tests, harnesses, inputs, outputs, and build artifacts outside the repository, for example in `/tmp/opencode/<topic>/`. Never commit or leave them in the project.

## Running solutions

Run from the repository root, writing build outputs outside the repo:

```bash
g++ -std=c++20 -O2 -o /tmp/opencode/kie LeetCode/Q0001/Kie.cpp && /tmp/opencode/kie
python3 LeetCode/Q0007/Kie.py
javac -d /tmp/opencode/out LeetCode/Q0003/Kie.java && java -cp /tmp/opencode/out Kie
node LeetCode/Q0087/Kie.js
dotnet run LeetCode/Q0020/Kie.cs    # file-based app; .NET 10 in this container
go run LeetCode/Q0090/Kie.go
```

Dart is one of the supported practice languages, but the `dart` executable is not installed in this container. If the user picks Dart, tell them instead of silently switching languages.

Verify the sample runs before declaring work done. Some older solutions are incomplete or fail as-is; do not repair them unless asked.

Do not leave `*.class`, binaries, Python caches, or generated test files in the repository; `.gitignore` only covers `*.class`.
