# convTools

Cheat sheets for the terminal, for DevOps work: Docker, Kubernetes, git, networking, Terraform, Ansible and more. Each sheet is a plain text file, and each file is a command that prints it. You forget a flag, you type `dockerref`, and the answer is on the screen, next to your work.

```
$ dockerref
DOCKER · commands

  Everything: dockerRules
  Build images and run them as containers. Compose: many at once.

┌──────────────────────────────────┬────────────────────────────────────┐
│ Command                          │ What it does                       │
├──────────────────────────────────┼────────────────────────────────────┤
│ docker build -t app:1.0 .        │ build an image from ./Dockerfile   │
│ docker logs -f web               │ the logs, live                     │
…
```

The sheets are a help to learn and to remember, not the only source: every long sheet ends with where to read more.

It works on any Linux with zsh or bash, and needs only `cat`, `awk` and `less`. With [kitty](https://sw.kovidgoyal.net/kitty/), `refs <sheet>` opens a new window.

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

The short ones fit on one screen. Every topic has a `Rules` sheet, and every sheet names the ones to read next. The catalog, `refs`, is at the root with the docs and the scripts.

## Install

```bash
git clone https://github.com/DBramC/convTools ~/.convTools               # English
git clone -b greek https://github.com/DBramC/convTools ~/.convTools      # Greek
~/.convTools/install.sh
```

Open a new terminal and type `refs`. Update with `git -C ~/.convTools pull`.

| Branch | Language |
|---|---|
| `main` | English |
| `greek` | Greek, with the technical terms in English |

## Scripts

| File | What it does |
|---|---|
| `install.sh` | Appends one marked block to `~/.zshrc` or `~/.bashrc` (`install.sh bash` to choose). The block only sources `convtools.zsh` or `convtools.bash`, so a `git pull` updates everything. It keeps a backup first, and does nothing if the block is already there. |
| `uninstall.sh` | Deletes that block and nothing else, from its start line to its end line, after a backup. If the block looks broken it changes nothing and tells you. The sheets stay in `~/.convTools`. |
| `convtools.zsh`, `convtools.bash` | Make an alias of every sheet, and the `refs` command. |
| `catalog.awk` | Sorts and filters the catalog for `refs`. |
| `check.py` | Checks every sheet against `convRules.md`. Needs Python 3, only if you write sheets. |

## Your own sheets

Put them in `~/.convTools/local/`, which git ignores: they become aliases like the others, a sheet there wins over one of the repo with the same name, and `git pull` never touches them. Rows in `local/refs` join the catalog.

## Contributing

Sheets follow **`convRules.md`**: names, the layout of each kind, tables, and the catalog. Agents read it too, so a sheet written by hand and one written by an agent look the same. Run `python3 check.py` before a pull request: it must print `OK`.

Want a different format for your own copy? Change `convRules.md`, and the same numbers or words in `check.py`.

Want the sheets in another language? It becomes a new branch, with its own `<language>convRules.md`: [`AGENTS.md`](AGENTS.md) has the steps.

**Working with an AI agent?** [`AGENTS.md`](AGENTS.md) tells it how to add or remove a topic, how to check commands on the machine first, and how the two branches stay in step.

## License

[MIT](LICENSE.md)
