# convRules: how a sheet is written

A **sheet** is one cheat sheet: a plain text file with no dot in its name, in `keys/`, `ref/`, `conv/`, `rules/` or `local/`. Each sheet is also an alias that prints it. `refs` (the catalog) and the files at the root are not sheets.

Every sheet follows these rules, whoever writes it: a person or an agent. `check.py` checks the parts that a program can check (names, line 1, the link line, sections, tables, widths, length), so run it after every change:

```bash
python3 ~/.convTools/check.py            # everything, local/ included, and the catalog
python3 ~/.convTools/check.py dockerref  # one sheet
```

It must print `OK`. The rest (what goes in a sheet, the style) is for the writer.

Templates of every kind, and the steps to write a sheet by hand, are in `localDev/`. `check.py` checks the templates too, with the repo's rules, so **a change to a rule is also a change to the templates**, in both branches.

This file is the source. A language branch also has it translated as `<language>convRules.md` (`greekconvRules.md` on `greek`): it says the same, with examples in that language.

**Want a different format?** Change this file (and its translations), then the same numbers or words in `check.py` (`MAX_COLS`, `TABLE_COLS`, `MAX_LINES`, `WORDS`), then bring the sheets and the templates in line until `check.py` prints `OK` again.

**Rules only for you?** Copy this file to `local/convRules.md` and change the copy. Git ignores `local/`, and on your machine it replaces this file for the sheets and templates of `local/`, for you and for agents; the repo's sheets keep these rules. The numbers and words that `check.py` checks change in a ```` ```check ```` block in the copy (`localDev/README.md`). For more than numbers and words, make your own check too: copy `check.py` to `local/check.py` and change it; `check.py` then runs your copy. A sheet you send to the repo must still pass the repo's check and rules: `python3 check.py --repo`.

## 1. Names

A sheet's file name is **topic + kind**, and the kind decides the layout.

- **topic**: the tool or technology, lowercase letters and digits only: `docker`, `kubectl`, `k8s`, `net`.
- **kind**: exactly one of these:

| Kind | Is | Size |
|---|---|---|
| `keys` | short: the keys of a program | at most 40 lines |
| `ref` | short: the commands of a tool | at most 40 lines |
| `conv` | short: knowledge, the concepts and the mistakes to recognize | at most 40 lines |
| `Rules` | long: everything about the topic | at most 200 lines |

- The repo keeps each sheet in the folder of its kind: `keys/`, `ref/`, `conv/`, `rules/` (`dockerref` → `ref/dockerref`, `dockerRules` → `rules/dockerRules`). `local/` is flat. The root has no sheets.
- Every topic has **one** `Rules` sheet and one or more short sheets. A short sheet may belong to another topic's `Rules` (`kubectlref` → `kubectlRules`, `k8sconv` → `k8sRules`).
- `Rules` always with a capital R.
- No dot in the name: a file with a dot (`README.md`, `check.py`) is not a sheet and gets no alias.
- `refs` is the catalog, not a sheet. Never name a file `<topic>refs`.
- Before choosing a topic name, check it is not a command already: `type <name>`.

## 2. Words

The fixed words, in the language of the branch. A sheet uses one language throughout.

| Where | `main` (English) | `greek` |
|---|---|---|
| title of `keys` | `keys` | `πλήκτρα` |
| title of `ref` | `commands` | `εντολές` |
| title of `conv` | `what to know` | `ό,τι πρέπει να ξέρεις` |
| title of `Rules` | `everything` | `όλα` |
| link label for a `Rules` | `Everything:` | `Όλα:` |
| link label for a `keys` | `Keys:` | `Πλήκτρα:` |
| link label for a `ref` | `Commands:` | `Εντολές:` |
| link label for a `conv` | `Knowledge:` | `Γνώση:` |
| link label for other topics | `See also:` | `Δες και:` |
| last section of `Rules` | `More` | `Περισσότερα` |
| first section of `Rules`, usually | `How it works` | `Η λογική` |

## 3. Line 1 and the link line

**Line 1** of every sheet: the topic in capitals, ` · `, the title of the kind. Nothing else: no version, no parentheses.

```
DOCKER · commands
```

The topic in line 1 may be the full name (`KUBERNETES` for `k8s`, `NETWORKING` for `net`). A version or a note (Helm 4, GitHub CLI) goes in the description of a short sheet or the first lines of section 1 of a `Rules`.

**The link line** names the sheets to read next. Fields are separated by ` | `, each is `Label: name` or `Label: name, name`, and the labels come in this order, only the ones that exist:

```
Everything: x | Keys: x | Commands: x | Knowledge: x | See also: x, y
```

- Every sheet named is written under the label of its kind; `See also` takes sheets of other topics, of any kind.
- A short sheet's link line always starts with `Everything:` and its one `Rules` sheet.
- A `Rules` sheet's link line names every short sheet that points to it, and never uses `Everything:` (another `Rules` goes under `See also`).
- A sheet of the repo never names a sheet that exists only in `local/`: on another machine it is not there.
- Links go both ways when two topics are related: `kubectlref` names `k8sconv`, `k8sconv` names `kubectlref`.

## 4. Short sheets: `keys`, `ref`, `conv`

They fit on one screen, to print next to your work.

```
1   DOCKER · commands
2
3     Everything: dockerRules | See also: kubectlref
4     image = the template (build)   container = a running instance (run)
5
6   ┌──────────────────────────────────┬────────────────────────────────────┐
    │ Command                          │ What it does                       │
    ├──────────────────────────────────┼────────────────────────────────────┤
    │ docker build -t app:1.0 .        │ build an image from ./Dockerfile   │
    │ docker logs -f web               │ the logs, live                     │
    ├──────────────────────────────────┼────────────────────────────────────┤
    │ docker compose up -d --build     │ start everything in compose.yaml   │
    └──────────────────────────────────┴────────────────────────────────────┘

      -e KEY=val   environment variable        -v ./data:/data   folder
```

| Line | What |
|---|---|
| 1 | `TOPIC · title` (§3) |
| 2 | empty |
| 3 | the link line, indented by 2 |
| 4 | the description, indented by 2: what it is, in one sentence, two lines at most. Starts with what the tool does, not with "This sheet…" |
| 5 (or 6) | empty |
| then | one table with the most used things, in groups split by `├──┼──┤`. A second table or a small diagram only when the topic needs it (`httpconv`: methods and status codes) |
| last | 2 to 4 lines of notes, indented by 2: flags, a warning, where to look next |

- A `ref` lists commands: what you type and what it does.
- A `keys` lists keys: `Ctrl+a / Ctrl+e │ start / end of line`.
- A `conv` is not a list of commands: it is the concepts and the errors you must recognize (`connection refused` and `timeout` in `netconv`), in as few words as possible. A diagram or a short example (YAML, a Jenkinsfile) is welcome.

## 5. Long sheets: `Rules`

```
1   DOCKER · everything
2   Commands: dockerref
3
4   1. How it works
    ═══════════════

      Dockerfile ──build──▶ image ──run──▶ container

    ┌─────────────┬─────────────────────────────────────────────────────────┐
    │ Term        │ What it is                                              │
    ...

    2. docker run options
    ═════════════════════
    ...

    8. More
    ═══════

      docs.docker.com | docs.docker.com/reference/dockerfile
```

| Line | What |
|---|---|
| 1 | `TOPIC · title` (§3) |
| 2 | the link line, NOT indented |
| 3 | empty |
| then | numbered sections |

- **Section heading:** `N. Title`, numbered from 1 with no gaps, a line of `═` exactly as long as the heading under it, and one empty line before and after.
- **Section 1** explains how the tool works: usually titled `How it works`, with a small diagram (`──▶`) and a table `Term │ What it is`. A topic with a more natural start may name it otherwise (`1. Modes` in `vimRules`, `1. The fields` in `cronRules`).
- **Middle sections:** tables of commands or options, short code examples indented by 2, common mistakes, debugging, what never goes into git.
- **The last section** is always `More`: man pages, official docs, a book or a site, in 1 to 3 lines. A sheet is a help to learn and to remember, not the only source: `More` says where to go on.

## 6. Tables

- Characters: `┌ ┬ ┐ ├ ┼ ┤ └ ┴ ┘ │ ─`. Spaces, never tabs.
- A table is **73 columns** wide, from `┌` to `┐`, and starts in column 1.
- Usual column widths (the inner widths, between the `│`): `ref` 34 + 36, `keys` and `conv` 18 + 52. Use another split only when the content needs it (short commands and long explanations: `bashref` 24 + 46); the total stays 73.
- Every cell: one space on the left, then filled with spaces up to the next `│`.
- Text that does not fit goes on to the next table line, with the first cell empty. A long command breaks with ` \` and goes on indented by 2:

  ```
  │ docker run -d -p 8080:80 \       │ run in the background, port        │
  │   --name web app:1.0             │ host:container, with a name        │
  ```

- Groups inside a table are split by `├──┼──┤`, never by empty lines.
- The first row is the header: `Command │ What it does`, `Keys │ What it does`, `Term │ What it is`.

## 7. Text

- **Width:** no line longer than 78 columns.
- **Language:** the language of the branch. On `greek`: Greek, with the technical terms in English (pod, commit, state, flag).
- **Short:** imperative or a noun phrase, not full sentences: "delete the container", "the logs, live".
- **Separators:** items of a list on one line are separated by ` | `: `man ssh | man ssh_config`. `·` only in line 1. If both sides are commands and `|` would read as a pipe, write "and" or use two lines.
- `/` separates pairs: `Ctrl+a / Ctrl+e │ start / end of line`.
- **Keys** are written `Ctrl+a`, `Alt+.`, `Shift+Tab`, `Super+Enter`.
- **A warning** is `!` and a few words: `(the data is lost!)`.
- **Examples** use neutral names: `alice`, `web`, `shop`, `app:1.0`, `example.com`. Never a real person's username, host or token.
- **True on the machine:** check every command and key on a real machine (`<tool> --help`, `bindkey`, `bind -P`) instead of writing from memory. When a flag was renamed in a new version, write the new one and, once, the old one in parentheses.
- **Things that change:** versions, dates, limits and durations change over time. Check them with an internet search before you write them, and add a few words saying so: `# versions change: check online`.

## 8. The catalog: `refs`

Every topic with a short sheet has one row in `refs` (or in `local/refs` for a sheet of `local/`). The `refs` command finds the rows by their shape, so the shape is fixed:

```
  docker    │       ref        │ Dockerfile, compose, debug
```

- Three cells split by `│`: the topic (2 spaces, then padded to 10), the kinds (18), the description.
- In the kinds cell each kind has a fixed place: `keys` after 1 space, `ref` after 7, `conv` after 12. `Rules` is never written: every topic has one.

  ```
    term      │ keys             │ terminal: zsh, bash
    net       │       ref  conv  │ networking for DevOps: start here
    yaml      │            conv  │ syntax and traps
  ```

- The description: a few words, at most 40 characters.
- **Order:** four groups, in this order, with no empty lines between them: topics with `keys`; with `ref` only; with `ref` and `conv`; with `conv` only, `commit` first. Inside a group, related topics stay next to each other (`docker`, `kubectl`, `kind`, `helm`).
- Plain `refs` shows the `keys` and `ref` groups and `commit`; the other `conv` topics only in `refs conv`. The line starting with `  → ` points there and shows only in plain `refs`.
- Each view, with `local/refs`, fits on one screen with the prompt (about 43 lines).
