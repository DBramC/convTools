# convTools: instructions for agents

**The user's own instructions first.** If `~/.convTools/local/AGENTS.md` exists, the user wrote their own instructions for agents: read it and follow it in place of this file. Three rules hold even then, because they protect the repo and the framework:

1. Nothing from `local/` is ever committed to the convTools repo.
2. Anything that goes into the repo passes `python3 ~/.convTools/check.py --repo` first.
3. `local/` cannot replace the framework: the aliases (`convtools.zsh`, `convtools.bash`), the catalog (`catalog.awk`) and the rc block (`install.sh`, `uninstall.sh`). To change those, the user forks the repo.

`~/.convTools` is a git repo of cheat sheets in plain text, to read in the terminal. It is a generic tool: it works on any Linux with zsh or bash and needs only `cat`, `awk` and `less` (and kitty, if there is one). The sheets are in four folders, one per kind (`keys/`, `ref/`, `conv/`, `rules/`), and every sheet becomes an alias of the same name that prints it:

```
dockerref             prints ~/.convTools/ref/dockerref
dockerref gitref      prints both, one after the other
refs                  the catalog, printed from the top of the screen
refs conv             only the topics with a conv sheet (same for keys, ref). Plain refs
                      shows keys, ref and commitconv, and points to refs conv
refs dockerRules      opens a sheet in a new terminal window, in less
refs gitref helmref   several in one window, as pages: :n next, :p previous
```

Read this whole file, and `convRules.md`, before you change or add anything. **`convRules.md` is the format: names, the layout of each kind, the words, tables, the catalog.** Every sheet you write follows it, and `python3 ~/.convTools/check.py` must print `OK` when you finish.

**The user's own rules.** If `local/convRules.md` exists, it is the user's own version of `convRules.md`. It is in `local/` with the personal sheets, so git ignores it and it holds only on this machine. Here it replaces `convRules.md` and `<language>convRules.md` **for the sheets and templates of `local/`**: read it for those, and tell the user that you follow it. The repo's sheets and templates always follow `convRules.md`. `check.py` does the same, and says so (`rules: local/convRules.md`). In the same way, if `local/check.py` exists, `python3 ~/.convTools/check.py` runs it in place of the repo's check, and says so (`check: local/check.py`). Two limits keep them from breaking the repo:
- A sheet or template that goes into the repo is shared with everyone, so it must also pass the repo's check and rules: `python3 ~/.convTools/check.py --repo` before every commit to convTools.
- Never commit `local/convRules.md` or `local/check.py`, and change them only when the user asks.
- A change to the repo's `check.py` goes into the repo's file, never into `local/check.py`.

**What it is, and what it is not.** A help to learn and remember what a DevOps engineer needs: you print a sheet, read it, and find it again when you forget. It is not the only source of knowledge, so every `Rules` sheet ends with a section that says where to go on (man, official docs, a book).

**Generic and personal.** The repo has only what holds everywhere. What belongs to one machine (the keys of a window manager, one person's Neovim, aliases) goes in `~/.convTools/local/`, which git ignores (`.gitignore`). The user keeps it where they like, e.g. in their dotfiles. See §4.

**The name of the folder.** It used to be `~/.referenceAlias`: it started with the developer writing an alias in `~/.zshrc` for every cheat sheet, an alias that ran `cat` on a file. When the sheets became a system (keys, ref, conv, Rules) with a catalog and aliases that are created automatically, it was renamed `~/.convTools`, after `conv`. If you find `referenceAlias` in an old config or on another machine, it is the same folder.

**Why `conv`.** The kind `conv` is named after `convcommit` (today `commitconv`, the Conventional Commits sheet): it was the first sheet, and the whole idea started from it. The catalog does not say so. If the user asks why it is called that, this is the answer.

## 1. Branches

| Branch | Sheets, `refs`, `README.md`, `localDev/` | Only on this branch | Everything else |
|---|---|---|---|
| `main` | English | | English |
| `greek` | Greek, technical terms in English | `greekconvRules.md` | the same files as `main` |

- The two branches differ **only in the sheets, `refs`, `README.md`, `localDev/` (the templates), and the translated rules**: they are in the branch's language. `AGENTS.md`, `convRules.md`, `LICENSE.md`, the scripts, `convtools.zsh`, `convtools.bash`, `catalog.awk` and `check.py` are the same in both, in English.
- A change to a shared file is made on `main` and merged into `greek` (`git checkout greek && git merge main`). Shared files merge cleanly, because they never differ between the branches; only `README.md` stops at a conflict (next point).
- If the merge also touches sheets (they changed on both branches), keep the branch's own version of every sheet, `refs` and `README.md` before you commit the merge: `git checkout HEAD -- keys ref conv rules refs README.md localDev`. Otherwise git can merge English lines into a Greek sheet. Then check that no line 1 uses the other language's title.
- `README.md` says the same in both languages. Change it on `main`, then write the same change in Greek on `greek`: the merge stops at a conflict in `README.md`, resolve it with the Greek text. Keep the kinds (`keys`, `ref`, `conv`, `Rules`), commands, file names and technical terms in English.
- `convRules.md` is the source of the rules. `greekconvRules.md` is its Greek translation, on `greek` only, for people who write Greek sheets. A change to `convRules.md` (on `main`) is written in Greek in `greekconvRules.md` too (on `greek`), in the same commit as the merge. If the two ever disagree, `convRules.md` wins.
- A new or changed sheet goes into both branches, each in its language, with the same layout, the same tables and the same lines where possible. If you can write only one language, write it and tell the user that the other branch still needs it.
- Find the branch of this machine with `git -C ~/.convTools branch --show-current`, and write in its language.

### Another language

If someone wants the tool in another language, it becomes a new branch, made like `greek`:

1. Name the branch after the language, in English and lowercase: `german`, `spanish`. Create it from `main`: `git checkout -b german main`.
2. On `main`: add the language's column to the Words table of `convRules.md` (§2) and its words to `WORDS` in `check.py`. Commit, then merge `main` into every language branch. The shared files stay in English.
3. On the new branch, translate:
   - every sheet, with the same layout, tables and names. Topic names, kinds (`keys`, `ref`, `conv`, `Rules`), commands and technical terms stay in English;
   - `refs`: its header and synopsis, and the descriptions of the rows (at most 40 characters);
   - `README.md`;
   - `localDev/`: the templates and their `README.md`, with the same layout.
4. Create **`<language>convRules.md`** at the root (`germanconvRules.md`): `convRules.md` translated, with its examples taken from the translated sheets. It exists only on that branch, like `greekconvRules.md` on `greek`.
5. `python3 check.py` must print `OK`. Push the branch, and add it to the branch tables of this file and of `README.md` in every branch.

**Translation style.** This applies to every translation: sheets, `refs`, `README.md`, the translated rules, and every later change to them. Write in plain, everyday language, as in the README of a professional repository that describes features and related topics: no slang, no humor, no word-for-word phrasing. Write natural sentences of the target language, with its own grammar and word order; never copy the English sentence structure. Keep topic names, kinds, commands, file names and technical terms in English. Read the result once as a native reader would: anything that sounds translated is rewritten.

## 2. Names

Name = **topic + kind** (`dockerref`, `k8sconv`, `gitRules`). The full rules are in `convRules.md` §1. In short:

| Kind | Has | Examples |
|---|---|---|
| `keys` | short: the keys of a program | `termkeys`, `vimkeys`, `k9skeys` |
| `ref` | short: the commands of a tool | `dockerref`, `gitref`, `netref` |
| `conv` | short: knowledge, what to know | `commitconv`, `yamlconv`, `netconv` |
| `Rules` | long: everything about the topic | `dockerRules`, `netRules` |

- One topic per tool. Even when two tools look alike (terraform and opentofu), each has its own files, and neither mentions the other.
- A general topic points to the specific ones: `netconv` names `dnsconv`, `httpconv`, `tlsconv`.

## 3. Install on a new machine

1. Clone the repo to `~/.convTools`, on the branch of the user's language:

   ```bash
   git clone -b greek https://github.com/DBramC/convTools ~/.convTools   # or main
   ```

   Updates: `git -C ~/.convTools pull`.
2. Run:

   ```bash
   ~/.convTools/install.sh          # for the shell in $SHELL
   ~/.convTools/install.sh bash     # or name it: zsh | bash
   ```

   It appends one block to the end of `~/.zshrc` or `~/.bashrc`, between two marker lines. The block is only comments and one line that sources `~/.convTools/convtools.zsh` (or `.bash`): all the code is in the repo, so a `git pull` updates it and the block never changes.

   ```
   #################### CONV TOOLS (start) ####################
   # comments: what it gives, how it goes away
   [[ -f ~/.convTools/convtools.zsh ]] && source ~/.convTools/convtools.zsh
   #################### CONV TOOLS (end) ######################
   ```

   If the block is there already, it does nothing. Before it writes, it keeps a copy of the rc in `~/.convTools/backup/` (`zshrc-before-install-<time>`; uninstall makes `…-before-uninstall-…`), which git ignores: never put backups in the home folder. It changes nothing else in the file.

   `~/.convTools/uninstall.sh` takes it out: it deletes from the start line to the end line and nothing else, and only if it finds exactly one of each, in the right order. Otherwise it leaves the file as it is and tells the user to delete the block by hand. The sheets stay in the folder.

   **Rules for the block:**
   - The two marker lines are the same in `install.sh` and `uninstall.sh`. Never change one without the other: a block written with old markers would no longer come out.
   - What the user changes INSIDE the block is lost on uninstall. Their own settings go outside it.
   - Never edit the user's rc by hand for convTools. What the shell needs changes in `convtools.zsh` / `convtools.bash`, which the block sources.
   - Only zsh and bash. For another shell (fish etc.), ask the user before you write anything.

3. The new window depends on the user's terminal. `refs <sheet>` opens kitty if there is one, otherwise less in the same terminal. For another terminal, change the `kitty …` line in `convtools.zsh` / `convtools.bash`. Find which terminal they use (`echo $TERM`, `ps -o comm= -p $PPID`). The `less …` part stays as it is: `less -c -Ps"$lessprompt" $files`. The terminal must start inside the folder, so that the less prompt shows the sheet's short path (`ref/dockerref`):

   | Terminal | Line |
   |---|---|
   | kitty | `kitty --detach --directory ~/.convTools --title "${files[*]}" less …` |
   | alacritty | `alacritty --working-directory ~/.convTools --title "${files[*]}" -e less … &!` |
   | gnome-terminal | `gnome-terminal --working-directory ~/.convTools --title "${files[*]}" -- less …` |
   | konsole | `konsole --workdir ~/.convTools -e less … &!` |
   | wezterm | `wezterm start --cwd ~/.convTools -- less … &!` |
   | none of these, tmux | `(cd ~/.convTools && less …)` in the same terminal: the code does this already without kitty |

   In bash `&!` is written `& disown`. This is a change to a shared file: ask the user whether it is for their machine only (then it stays a local change they must keep across pulls) or for everyone (then it goes on `main`).

4. Open a new terminal or run `source ~/.zshrc`, and try `refs` and an alias.

## 4. Personal sheets: `local/`

A sheet that lists keys that do not exist on the user's machine is worse than no sheet. So the repo has only generic sheets, and personal ones stay in `~/.convTools/local/`:

```
~/.convTools/
  ref/dockerref, rules/gitRules, …   the repo: true everywhere
  local/                     the user's, outside git: sheets flat (no kind folders)
    i3keys, i3Rules          one setup: their keys, their config
    termkeys                 same name as a generic sheet: this one wins
    refs                     their rows in the catalog, their aliases
    convRules.md, check.py   their own rules and check, if they made them (§9)
    AGENTS.md                their own instructions for agents (§9)
    templates/ref, …         their own templates, the only folder (§9)
```

- **Aliases:** a file in `local/` becomes an alias like all others. If it has the name of a sheet of the repo, the alias, `refs <name>` and `check.py` take the local one. So the user has their own version, e.g. a `termkeys` with their own bindkeys, without changing a file of the repo, and `git pull` never conflicts.
- **`local/refs`:** their topic rows, in the shape of the catalog (`convRules.md` §8). `refs` merges them with the repo's and sorts them together. Anything else in it (e.g. a table of their aliases and keys) prints at the end of the catalog.
- **Generic or personal?** If it holds on every machine with the tool at its defaults, it goes in the repo. If it depends on a config (bindkey, `~/.config/i3/config`, Neovim plugins, aliases, the username), it goes in `local/`.
- A sheet of the repo never points to a sheet of `local/`: on another machine it is not there.
- For a new user: write their sheets in `local/` from their own config (§5), and their rows in `local/refs`.

## 5. Before you write: check on the machine

Every line of a sheet must be true **on this machine**. Never write from memory what you can check.

| For | Look at |
|---|---|
| zsh keys | `zsh -ic bindkey` |
| bash / readline keys | `bind -P`, `~/.inputrc` |
| kitty keys | `map` in `~/.config/kitty/kitty.conf`, and kitty's defaults |
| i3 / sway keys | `grep bindsym ~/.config/i3/config` (or `~/.config/sway/config`), and the `mode`s |
| Neovim keys | `~/.config/nvim/`, and `:map` / `:Telescope keymaps` inside nvim |
| commands and flags | `<tool> --help`, `<tool> <subcommand> --help`, `<tool> version` |
| what is installed | `which <tool>`, `<tool> --version` |

- When a flag was renamed in a new version (e.g. Helm 4 renamed `--atomic` to `--rollback-on-failure`), write the new one and, once, the old one in parentheses.
- **Things that change:** versions (of tools, providers, modules, API versions), dates (a release, a retirement), limits and durations (e.g. certificate lifetimes), and the state of a project or a chart repository change over time. Check each one with a web search before you write it, as well as claims about a tool that is not installed here and every link. In the sheet, add a few words saying it changes and should be checked online: `# versions change: check online`. When you update a sheet, search again.
- When a tool is not installed and you cannot check it, tell the user when you finish.

## 6. New topic, step by step

Start every new sheet from the template of its kind: the user's own in `local/templates/<kind>` (`local/templates/ref` …) if it exists, for a personal sheet; otherwise the repo's in `localDev/` (`template.keys`, `template.ref`, `template.conv`, `template.Rules`). A sheet for the repo always starts from `localDev/`: the same templates people use without an agent (`localDev/README.md`). The template gives the layout; `convRules.md` decides everything else. Watch for these:

- **The templates are skeletons.** `template.Rules` has 3 sections; a real `Rules` has as many as the topic needs (usually 6 to 8), with `1. How it works` first and `More` last. Expand it, do not only fill the gaps. A short sheet gets the rows its topic needs, in groups, up to the line limit.
- **No placeholder stays.** Replace `TOPIC`, `topic`, `other…` and every `<…>`. In the link lines keep only sheets that exist; `check.py` reports a link to `topicRules` or `otherref` in a real sheet.
- **The rules win.** If a template and `convRules.md` disagree, `convRules.md` is right: fix the template in both branches, in the same commit. `check.py` checks the templates on every full run, with the repo's rules, so a template that falls behind fails the check.


1. Choose the kind and the name (`convRules.md` §1), and whether it is generic (repo) or personal (`local/`, §4). Ask the user before you make a topic they did not ask for.
2. Check the tool on the machine (§5).
3. Copy the templates and write the short sheet(s) and the `Rules` sheet in the folder of their kind (`~/.convTools/ref/dockerref`, `~/.convTools/rules/dockerRules`) or in `~/.convTools/local/`, in the layout of `convRules.md`. Link related topics both ways.
4. Add one row to `refs` (generic) or `local/refs` (personal), in the right group (`convRules.md` §8).
5. Run `python3 ~/.convTools/check.py`: it must print `OK`.
6. Try it in a new shell: `zsh -ic '<short>; <long>; refs; refs <kind>'`. The rc needs no change: the alias is created automatically.
7. Generic: write it in the other branch's language too (§1), update the topic table of `README.md` if it has one, and commit. Personal: wherever the user keeps `local/`, e.g. their dotfiles.

## 7. Removing a topic

1. Find what points to it: `grep -rn '<topic>\(keys\|ref\|conv\|Rules\)' ~/.convTools` (with `local/`). Delete or change those links, so that no sheet points to something that does not exist.
2. Delete the topic's files (the short sheet(s) and the `Rules`).
3. Delete its row from `refs` or `local/refs`.
4. If a personal alias or key left the machine (e.g. an alias in `~/.zshrc`), delete it from the sheets of `local/` and from the aliases of `local/refs`.
5. `python3 ~/.convTools/check.py`, then `git rm` in the repo where it was (convTools, in both branches, or the dotfiles).
6. Open shells keep the alias until `source ~/.zshrc` or a new terminal.

To remove only one kind (e.g. `dnsref`, keeping `dnsconv`): delete only that file, take the kind out of the catalog row and move the row to its new group, and take `dnsref` out of the link lines of the others. `check.py` finds the links you missed.

## 8. Files that are not sheets

The root holds only these: the sheets are in `keys/`, `ref/`, `conv/`, `rules/` and `local/`, and only files there become aliases. Keep a dot in the name of a new helper file anyway, so it can never be taken for a sheet.

| File | What it is |
|---|---|
| `AGENTS.md` | this file |
| `convRules.md` | the format of the sheets and the catalog |
| `README.md` | for people: what it is, how to install |
| `LICENSE.md` | MIT |
| `refs` | the catalog (no dot, but `refs` is a function, never an alias) |
| `catalog.awk` | how `refs` merges, filters and sorts the catalog |
| `convtools.zsh`, `convtools.bash` | the aliases and `refs`: what the block in the rc sources |
| `install.sh` | appends the block to the shell's rc (§3) |
| `uninstall.sh` | takes it out, and only it (§3) |
| `check.py` | checks sheets and catalog against `convRules.md`. Needs Python 3, only to write sheets |
| `<language>convRules.md` | `convRules.md` translated, only on that language's branch (`greekconvRules.md` on `greek`, §1) |
| `localDev/` | a template per kind (`template.ref` …), the start of every new sheet (§6), and `README.md`: how to write a sheet by hand, without an agent. In the branch's language |
| `local/convRules.md` | the user's own rules, if they made one: on this machine they replace `convRules.md`. Outside git, with `local/` |
| `local/check.py` | the user's own check, if they made one: on this machine it runs in place of `check.py` (`--repo` runs the repo's). Outside git, with `local/` |
| `keys/`, `ref/`, `conv/`, `rules/` | the sheets, one folder per kind (`rules/` holds the `Rules` sheets) |
| `.gitignore` | keeps `local/` and `backup/` out of the repo |
| `backup/` | copies of the rc from before install.sh and uninstall.sh changed it, outside git |
| `local/AGENTS.md` | the user's own instructions for agents, if they wrote them: followed in place of this file, apart from the three rules at its top. Outside git, with `local/` |
| `local/templates/<kind>` | the user's own templates (`ref`, `Rules`, `keys`, `conv`), if they made them: the start of their personal sheets. `check.py` checks them with the rules in use. Outside git, with `local/` |
| `local/` | the personal sheets and `local/refs` (§4), outside git |

## 9. `localDev/` and `local/`: templates and the user's own files

**`localDev/` is part of the repo.** It is on GitHub and in every clone, and `git pull` updates it:

```
localDev/
  README.md         the steps to write a sheet by hand, and how local/ works (for people)
  template.keys     a skeleton of each kind: line 1, the link line, the description,
  template.ref      a table 73 columns wide, the notes; template.Rules has sections 1,
  template.conv     2 and More
  template.Rules
```

- The templates are in the branch's language (`TOPIC · commands` on `main`, `ΘΕΜΑ · εντολές` on `greek`), like the sheets (§1).
- Their names have a dot, so they never become aliases. `check.py` checks them on every full run, always with the repo's rules: a template that falls behind `convRules.md` fails the check.
- When a rule of `convRules.md` changes, change the templates in the same commit, in both branches.
- Nothing personal goes into `localDev/`: it is the same for every user.

**`local/` is never on GitHub.** `.gitignore` lists it, so git does not see it: `git status` does not show it, `git pull` never touches it, and nothing in it reaches the repo. Never `git add -f` a file of `local/`. The user may keep `local/` elsewhere, e.g. in their dotfiles, and copy it to `~/.convTools/local/`.

**What `local/` can hold.** Each file takes the place of the repo's on this machine only, and deleting it brings the repo's back:

| In `local/` | Takes the place of | Read by |
|---|---|---|
| `<topic><kind>` | the repo's sheet with that name | the alias, `refs`, `check.py` |
| `refs` | adds rows to the catalog | `refs` |
| `convRules.md` | `convRules.md` (and `<language>convRules.md`) | you, `check.py` (its `check` block) |
| `check.py` | `check.py`; `--repo` runs the repo's | `check.py` |
| `AGENTS.md` | this file, apart from the three rules at its top | you |
| `templates/<kind>` | `localDev/template.<kind>`, for personal sheets | you, `check.py` |

**The framework stays.** The aliases (`convtools.zsh`, `convtools.bash`), the catalog (`catalog.awk`) and the rc block (`install.sh`, `uninstall.sh`) cannot be replaced from `local/`: they make the sheets work the same everywhere. A user who wants to change them forks the repo.

**Which template to start from:**

1. A sheet for the repo: always `localDev/template.<kind>`.
2. A personal sheet, and `local/templates/<kind>` exists: that one.
3. A personal sheet otherwise: `localDev/template.<kind>`.

Then, whichever it is: replace `TOPIC` (`ΘΕΜΑ`), `topic`, `other…` and every `<…>`; keep in the link lines only sheets that exist; expand a `Rules` to the sections its topic needs; add the catalog row; run `check.py` (§6).

**When the user wants their sheets to look different.** Follow these steps in this order, so the rules, the templates and the sheets always agree:

1. **Agree on the change.** Ask what should look different (widths, the length of a kind, the sections of a `Rules`, the words of line 1 and the link line, a new part every sheet must have) and say what it will change.
2. **Change the rules.** Copy `convRules.md` to `local/convRules.md` if it does not exist (on a language branch, start from `<language>convRules.md`), and write the change there. Numbers and words also go into its `check` block (`localDev/README.md`), so `check.py` checks them. A rule that is not a number or a word is checked only if the user wants their own `local/check.py`: ask.
3. **Make the templates.** For every kind the change touches, copy `localDev/template.<kind>` to `local/templates/<kind>` (or change the one there) and reshape it to the new rules.
4. **Check them.** `python3 ~/.convTools/check.py` checks `local/templates/` and the sheets of `local/` with the new rules: it must print `OK`. Fix the rules or the templates until it does.
5. **Write the new content** from `local/templates/<kind>`, into `local/` (§6). Run `check.py` again.
6. **The sheets already in `local/`.** `check.py` lists the ones that no longer match. Offer to bring them in line; do not change them unasked.

The repo's sheets and templates do not change: they keep the repo's rules. A personal sheet that the user later wants in the repo must pass `check.py --repo`, so it may need the repo's layout again.

**When the user wants templates of their own:**

```bash
mkdir -p ~/.convTools/local/templates
cp ~/.convTools/localDev/template.ref ~/.convTools/local/templates/ref     # one per kind they want
```

- The file is named after its kind only: `ref`, `Rules`, `keys`, `conv`. Another name is an error in `check.py`.
- Change it as the user asks. It follows `local/convRules.md` if it exists, otherwise `convRules.md`. `check.py` checks it with those.
- A kind they did not copy keeps the repo's template.
- After `git pull`, the repo's templates may change; theirs do not. If the user wants the changes, show them with `diff ~/.convTools/localDev/template.ref ~/.convTools/local/templates/ref`.
