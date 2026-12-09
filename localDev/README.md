# Writing a sheet by hand

These are templates for people who write their own sheets without an AI agent. An agent follows [`AGENTS.md`](../AGENTS.md) instead; the result is the same, because both follow [`convRules.md`](../convRules.md).

| Template | Copy it to | For |
|---|---|---|
| `template.keys` | `<topic>keys` | the keys of a program |
| `template.ref` | `<topic>ref` | the commands of a tool |
| `template.conv` | `<topic>conv` | knowledge: concepts and errors to recognize |
| `template.Rules` | `<topic>Rules` | everything about the topic; every topic has one |

The templates have a dot in their names, so they never become aliases. `check.py` checks them on every full run, with the repo's rules, so they always match `convRules.md`.

## `localDev/` and `local/`

**`localDev/` is part of the repo.** It is on GitHub and in every clone, and `git pull` updates it. The templates are in the branch's language (`TOPIC · commands` on `main`, `ΘΕΜΑ · εντολές` on `greek`). When a rule of `convRules.md` changes, the templates change with it, in both branches. Nothing personal goes here: it is the same for everyone.

**`local/` is never on GitHub.** `.gitignore` lists it, so git does not see it: `git status` does not show it, `git pull` never touches it, and nothing in it reaches the repo (never `git add -f` a file of it). To keep it safe and take it to other machines, keep a copy elsewhere, e.g. in your dotfiles.

**What `local/` can hold.** Each file takes the place of the repo's on your machine only; delete it and the repo's comes back:

| In `local/` | Takes the place of | More |
|---|---|---|
| `<topic><kind>` | the repo's sheet with that name | [Steps](#steps) |
| `refs` | adds your rows to the catalog | [Steps](#steps) |
| `convRules.md` | `convRules.md` | [Your own rules](#your-own-rules) |
| `check.py` | `check.py` (`--repo` runs the repo's) | [Your own check](#your-own-check) |
| `AGENTS.md` | the instructions for agents | [below](#your-own-templates-and-instructions) |
| `templates/<kind>` | `localDev/template.<kind>`, for your own sheets | [below](#your-own-templates-and-instructions) |

**The framework stays.** The aliases (`convtools.zsh`, `convtools.bash`), the catalog (`catalog.awk`) and the install scripts (`install.sh`, `uninstall.sh`) cannot be replaced from `local/`: they make the sheets work the same everywhere. To change them, fork the repo.

**Which template a sheet starts from:**

1. A sheet for the repo: always `localDev/template.<kind>`.
2. Your own sheet, and you have `local/templates/<kind>`: yours.
3. Your own sheet otherwise: `localDev/template.<kind>`.

## Steps

1. **Choose a topic and the kinds.** The topic is lowercase letters and digits (`docker`, `k8s`). Check that it is not a command already: `type <topic>`.
2. **Copy the templates** (yours from `local/templates/` if you made them). Your own sheets go in `local/`, which git ignores. A sheet for the repo goes in the folder of its kind.

   ```bash
   cd ~/.convTools
   cp localDev/template.ref   local/mytoolref        # your own
   cp localDev/template.Rules local/mytoolRules
   cp localDev/template.ref   ref/mytoolref          # for the repo: ref/, keys/, conv/, rules/
   ```

3. **Fill them in.**
   - Replace `TOPIC` with the topic in capitals and `topic` with the topic name (`mytoolRules`).
   - Replace every `<…>` with your text.
   - Versions, dates and limits change over time: check them with an internet search, and mark them as changing (`# versions change: check online`).
   - In the link lines, keep only the sheets that exist: a short sheet starts with `Everything: <topic>Rules`, and the `Rules` sheet names every short sheet of the topic. Delete `See also` if you have nothing to point to.
   - The `═` line under a heading is exactly as long as the heading.
   - Tables stay 73 columns wide: write inside a cell and pad it with spaces up to the next `│`. Text that does not fit goes on in the next row.
4. **Add the catalog row**, in `local/refs` for your own sheets or in `refs` for the repo. The kinds have fixed places (`convRules.md` §8):

   ```
     mytool    │       ref        │ what it is, at most 40 characters
   ```

5. **Check it:** `python3 ~/.convTools/check.py` must print `OK`. If not, it names the file, the line and the rule.
6. **Use it:** open a new terminal, then `mytoolref`, `refs`, `refs mytoolref`.

To send a sheet to the repo, open a pull request with the sheet(s) and the catalog row. Sheets go into both branches, each in its language (`AGENTS.md` §1); if you can write only one, say so in the pull request.

## Your own rules

To write your sheets in another format, make your own rules: copy `convRules.md` to `local/convRules.md` and change the copy.

- The copy is in `local/` with your own sheets: git ignores it, `git pull` never touches it, and it holds only on your machine. If you keep `local/` elsewhere (e.g. in your dotfiles), it goes with it.
- On your machine it replaces `convRules.md`, for you and for any agent (`AGENTS.md` says so).
- `check.py` reads the numbers and words it checks from a `check` block in the copy, in JSON. Write only what you change:

  ````markdown
  ```check
  {"MAX_COLS": 100, "TABLE_COLS": 95, "MAX_LINES": {"Rules": 300}}
  ```
  ````

  The keys are `MAX_COLS` (line width), `TABLE_COLS` (table width), `MAX_LINES` (per kind: `keys`, `ref`, `conv`, `Rules`) and `WORDS` (the words of line 1 and the link line, as in `check.py`). Another key, or JSON that does not parse, stops `check.py` with a message.
- While the copy exists, `check.py` prints `rules: local/convRules.md` on every run, so you always know which rules it uses.

Watch for these:

- Your rules apply to the sheets and templates of `local/`. The repo's sheets and templates keep the repo's rules, so your rules never report errors in them.
- A sheet you send to the repo must pass the repo's rules: `python3 ~/.convTools/check.py --repo`.
- The templates of `localDev/` keep the repo's rules (tables 73 columns wide). With other widths, make your own in `local/templates/` ([below](#changing-how-your-sheets-look)).
- The shape of a catalog row (`convRules.md` §8) cannot change: `refs` reads it.

## Changing how your sheets look

To give your own sheets another look (other widths, other sections, other words), do it in this order, by hand or by asking your agent:

1. **Rules:** copy `convRules.md` to `local/convRules.md` and write the change there, with the numbers and words in its `check` block ([Your own rules](#your-own-rules)).
2. **Templates:** copy the templates of the kinds you change to `local/templates/<kind>` and reshape them to your rules ([Your own templates](#your-own-templates-and-instructions)).
3. **Check:** `python3 ~/.convTools/check.py` checks your templates and the sheets of `local/` with your rules. It must print `OK`.
4. **Content:** write your new sheets from `local/templates/`, as in [Steps](#steps).
5. **Older sheets:** the ones in `local/` that no longer match are listed by `check.py`; bring them in line when you like.

The repo's sheets keep the repo's look and rules. To an agent, one sentence is enough, e.g. "make my sheets 100 columns wide, with a Security section in every Rules": its instructions (`AGENTS.md` §9) give it these steps.

## Example: your own `kubectlref`

**Only the content changes** (other commands, your aliases), the look stays: no rules, templates or check are needed.

```bash
cp ~/.convTools/ref/kubectlref ~/.convTools/local/kubectlref     # then change it
python3 ~/.convTools/check.py                                      # OK
```

From now on `kubectlref`, `refs kubectlref` and `check.py` use yours; `git pull` never touches it. To an agent: "make me my own kubectlref with …". Your copy still links to the repo's `kubectlRules`, which is allowed: a sheet of `local/` may point to the repo's sheets.

**The look changes too** (e.g. 100 columns wide): follow [Changing how your sheets look](#changing-how-your-sheets-look), only the steps you need:

| Step | When |
|---|---|
| `local/convRules.md` | always: it says what the new look is |
| its `check` block, e.g. `{"MAX_COLS": 100, "TABLE_COLS": 95}` | when numbers or words change |
| `local/templates/ref` | when more `ref` sheets will get this look; for one sheet it is a help, not a must |
| `local/check.py` | rarely: only for a rule that is not a number or a word, e.g. "every `ref` has a row for namespaces" |
| the new `local/kubectlref` | always, last; `check.py` must print `OK` |

To an agent: "make my kubectlref 100 columns wide, with …". Its instructions give it these steps.

## Your own check

The `check` block changes numbers and words. To check anything else (a section every `Rules` must have, a word that must never appear), make your own `check.py`:

```bash
cp ~/.convTools/check.py ~/.convTools/local/check.py
```

- `python3 ~/.convTools/check.py` then runs `local/check.py` in place of the repo's, with the same arguments and exit code, and prints `check: local/check.py` first.
- The copy works from `local/` as it is: it checks the same folders as the original. Add your checks to `check()` with `err(f, line, "message")`.
- It is in `local/`, so git ignores it, and if you keep `local/` in your dotfiles it goes with them.
- `python3 ~/.convTools/check.py --repo` runs the repo's check with the repo's rules: use it before you send anything to the repo.
- Your copy does not change when the repo's `check.py` does. After `git pull`, compare them: `diff ~/.convTools/check.py ~/.convTools/local/check.py`.
- Your copy checks the templates too, with its own numbers: if you change the widths, it reports them.

## Your own templates and instructions

**Templates.** The templates here are the repo's. To start your own sheets from templates of your own, put them in `local/templates/`, one file per kind, named after the kind:

```bash
mkdir -p ~/.convTools/local/templates
cp ~/.convTools/localDev/template.ref ~/.convTools/local/templates/ref    # then change it
```

- An agent starts a personal sheet from `local/templates/<kind>` when it exists, and from `localDev/` otherwise. A sheet for the repo always starts from `localDev/`.
- `check.py` checks your templates with the rules in use: your own `local/convRules.md` if you have one. A file there with another name is an error.
- A kind you did not copy keeps the repo's template.
- A folder in `local/` never becomes an alias.
- After `git pull` the repo's templates may change; yours do not. To see what changed: `diff ~/.convTools/localDev/template.ref ~/.convTools/local/templates/ref`.

**Instructions for agents.** To give agents instructions of your own, write `local/AGENTS.md` (start from a copy of `AGENTS.md`). The repo's `AGENTS.md` tells agents to follow yours in its place, apart from three rules that protect the repo: nothing from `local/` goes into the repo, anything for the repo passes `check.py --repo`, and the framework (aliases, catalog, install scripts) stays as it is.

The framework (aliases, catalog, install scripts) cannot be replaced from `local/`: see [`localDev/` and `local/`](#localdev-and-local).
