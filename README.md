# convTools

Cheat sheets for the terminal, for DevOps work: Docker, Kubernetes, git, networking, Terraform, Ansible and more. Each sheet is a plain text file with a command of the same name that prints it. Forgot a flag? Type `dockerref`, and the answer is on the screen, next to your work.

```
$ dockerref
DOCKER · commands

  Everything: dockerRules
  image = the template (build)   container = a running instance (run)

┌──────────────────────────────────┬────────────────────────────────────┐
│ Command                          │ What it does                       │
├──────────────────────────────────┼────────────────────────────────────┤
│ docker build -t app:1.0 .        │ build an image from ./Dockerfile   │
│ docker logs -f web               │ the logs, live                     │
…
```

The sheets help you learn and remember, but they are not the only source: every long sheet ends with pointers for further reading.

It works on any Linux with zsh or bash, and needs only `cat`, `awk` and `less`. If [kitty](https://sw.kovidgoyal.net/kitty/) is installed, `refs <sheet>` opens the sheets in a new kitty window.

## How it started

It started with one sheet, `convcommit`: the rules of [Conventional Commits](https://www.conventionalcommits.org), one word away while writing a commit message. That way of working (the rules of a tool, printed next to your work when you need them) grew into more: the commands of a tool, the keys of a program, the knowledge behind a topic, and a full sheet for each. The knowledge kind is still called `conv` after it, and that sheet is `commitconv` today.

## Commands

```
<topic><kind> [<topic><kind>]…   print sheets here:        dockerref gitRules
refs                             the catalog: every topic and its kinds
refs keys | refs ref | refs conv only the topics of that kind
refs <topic><kind>…              open sheets in a new terminal, in less (:n next, :p previous, q)
```

## Kinds

A sheet's name is a topic and a kind: `docker` + `ref` = `dockerref`.

| Kind | Folder | What it is | Examples |
|---|---|---|---|
| `keys` | [`keys/`](keys) | short: the keys of a program | `termkeys`, `vimkeys`, `k9skeys` |
| `ref` | [`ref/`](ref) | short: the commands of a tool | `dockerref`, `gitref`, `kubectlref` |
| `conv` | [`conv/`](conv) | short: knowledge, the concepts and the errors to recognize | `netconv`, `yamlconv`, `commitconv` |
| `Rules` | [`rules/`](rules) | long: everything about the topic | `dockerRules`, `k8sRules` |

The short ones fit on one screen. Every topic has a `Rules` sheet, and every sheet names the ones to read next. The catalog, `refs`, is at the root of the repo, with the documentation and the scripts.

## Install

You need zsh or bash, and git.

**1. Get the sheets.** Clone the repo into `~/.convTools`, in the language you want:

```bash
git clone https://github.com/DBramC/convTools ~/.convTools             # English
git clone -b greek https://github.com/DBramC/convTools ~/.convTools    # Greek
```

**2. Add it to your shell.**

```bash
~/.convTools/install.sh
```

This adds a few lines, between a start and an end marker, at the end of `~/.zshrc`, or of `~/.bashrc` if your shell is bash (`~/.convTools/install.sh bash` to choose). Nothing else in the file changes. A copy of the file as it was before is saved in `~/.convTools/backup/`.

**3. Try it.** Open a new terminal and type `refs`: the list of all sheets. Then type a name from the list, e.g. `dockerref`.

**Update:** `git -C ~/.convTools pull`

**Uninstall:**

```bash
~/.convTools/uninstall.sh    # takes those lines out of your rc, nothing else
rm -rf ~/.convTools          # deletes the sheets, and the backups inside it
```

| Branch | Language |
|---|---|
| `main` | English |
| `greek` | Greek, with the technical terms in English |

**Why `~/.convTools`, with a dot?** The tool adds one folder to your home, and the dot makes it hidden: it is there, but `ls ~` and file managers do not show it unless you ask for hidden files (`ls -a ~`), like `.ssh` or `.config`. So the home folder you look at every day stays uncluttered. Besides that folder, the tool changes only the block in your rc; its backups go inside the folder, not next to the rc.

## Scripts

| File | What it does |
|---|---|
| `install.sh` | Appends one block, between a start and an end marker, to `~/.zshrc` or `~/.bashrc` (`install.sh bash` to choose). The block only sources `convtools.zsh` or `convtools.bash`, so a `git pull` updates everything. It keeps a copy of the file first, in `~/.convTools/backup/`, and does nothing if the block is already there. |
| `uninstall.sh` | Deletes that block and nothing else, from its start line to its end line, after a copy in `~/.convTools/backup/`. If the block looks broken it changes nothing and tells you. The sheets stay in `~/.convTools`. |
| `convtools.zsh`, `convtools.bash` | Define an alias for every sheet, and the `refs` command. |
| `catalog.awk` | Sorts and filters the catalog for `refs`. |
| `check.py` | Checks every sheet against `convRules.md`. Needs Python 3, only if you write sheets. |

**Backups:** before they change your `~/.zshrc` or `~/.bashrc`, `install.sh` and `uninstall.sh` save a copy of it in `~/.convTools/backup/`, e.g. `zshrc-before-install-20261207-210100`. Git ignores that folder, so `git pull` never touches it. The scripts never put a backup back: `uninstall.sh` deletes only the block from your current rc, so lines you added after the install stay. Backups are safety copies: before you take anything from one, compare it with `diff ~/.convTools/backup/<file> ~/.zshrc`.

## Your own sheets

Put them in `~/.convTools/local/`, which git ignores: they become aliases like the others, a sheet there takes precedence over a repo sheet with the same name, and `git pull` never touches them. Rows in `local/refs` are added to the catalog.

To write a sheet by hand, start from the templates in [`localDev/`](localDev): one per kind, with the steps in its README.

`local/` can also hold your own version of the files around the sheets. On your machine each one takes the place of the repo's, and deleting it brings the repo's back:

| In `local/` | Takes the place of |
|---|---|
| `convRules.md` | the format rules |
| `check.py` | the check (`check.py --repo` runs the repo's) |
| `AGENTS.md` | the instructions for agents |
| `templates/ref`, `templates/Rules`, `templates/keys`, `templates/conv` | the templates in `localDev/`, for your own sheets |

The framework stays the same: the aliases (`convtools.zsh`, `convtools.bash`), the catalog (`catalog.awk`) and the install scripts. To change those, fork the repo. The details are in [`localDev/README.md`](localDev/README.md).

## Contributing

Sheets follow **`convRules.md`**: names, the layout of each kind, tables, and the catalog. Agents read it too, so a sheet written by hand and one written by an agent look the same. Run `python3 check.py` before a pull request: it must print `OK`.

Want a different format for your own copy? Change `convRules.md`, and the same numbers or words in `check.py`.

Want the sheets in another language? Each language is a separate branch, with its own `<language>convRules.md`: [`AGENTS.md`](AGENTS.md) has the steps.

**Working with an AI agent?** [`AGENTS.md`](AGENTS.md) tells it how to add or remove a topic, how to check commands on the machine first, and how the two branches stay in step.

## License

[MIT](LICENSE.md)
