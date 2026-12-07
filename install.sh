#!/usr/bin/env bash
# Adds convTools to your shell: appends ONE marked block to ~/.zshrc or ~/.bashrc, and changes nothing else.
# The file as it was before is kept in ~/.convTools/backup/.
#   ~/.convTools/install.sh          for the shell in $SHELL
#   ~/.convTools/install.sh bash     or name it: zsh | bash
# Running it again does nothing. ~/.convTools/uninstall.sh takes the block out.
set -euo pipefail

# Same two lines in uninstall.sh: it finds the block by them, so never change one without the other
BEGIN='#################### CONV TOOLS (start) ####################'
END='#################### CONV TOOLS (end) ######################'

dir=$HOME/.convTools
[[ -f $dir/refs ]] || { echo "No $dir/refs: the repo must be cloned to $dir" >&2; exit 1; }

sh=${1:-$(basename "${SHELL:-bash}")}
case $sh in
    zsh)  rc=${ZDOTDIR:-$HOME}/.zshrc ;;
    bash) rc=$HOME/.bashrc ;;
    *)    echo "Only zsh or bash, not '$sh'. Name it: install.sh zsh" >&2; exit 1 ;;
esac

touch "$rc"
b=$(grep -cxF "$BEGIN" "$rc" || true); e=$(grep -cxF "$END" "$rc" || true)
if (( b == 1 && e == 1 )); then echo "Already in $rc, nothing changed."; exit 0; fi
if (( b || e )); then
    echo "$rc has half or two convTools blocks (start lines: $b, end lines: $e). Nothing changed: fix it by hand." >&2
    exit 1
fi

# The block: comments, and one line that sources the shell's file of the repo
block() { cat <<END_OF_TEXT
# Added by ~/.convTools/install.sh. ~/.convTools/uninstall.sh deletes from the start line to the end
# line and nothing else: put your own settings outside this block.
#
# convtools.$sh does it all, so  git -C ~/.convTools pull  updates it:
#   <name> [<name>…]   every sheet in ~/.convTools and ~/.convTools/local is an alias that prints it
#   refs               the catalog;  refs keys | refs ref | refs conv  only that kind
#   refs <name>…       the sheets in a new kitty window (without kitty, here), in less: :n :p, q
[[ -f ~/.convTools/convtools.$sh ]] && source ~/.convTools/convtools.$sh
END_OF_TEXT
}

# The rc as it was, in ~/.convTools/backup/ (git ignores it), so the home folder gets no extra files
name=${rc##*/}
mkdir -p "$dir/backup"
backup=$dir/backup/${name#.}-before-install-$(date +%Y%m%d-%H%M%S)
[[ -e $backup ]] && backup+=.$$   # two runs in the same second keep both backups
cp -p "$rc" "$backup"

{
    # One empty line between your last line and the block, unless there is one already (uninstall leaves it);
    # a newline first if the file does not end with one
    [[ -s $rc && -n $(tail -c1 "$rc") ]] && echo
    [[ -s $rc && -n $(tail -n1 "$rc") ]] && echo
    echo "$BEGIN"
    block
    echo "$END"
} >> "$rc"

echo "Added the convTools block at the end of $rc."
echo "Backup of the file before: $backup"
echo "Open a new terminal or run:  source $rc      then:  refs"
