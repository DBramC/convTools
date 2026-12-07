#!/usr/bin/env bash
# Takes convTools out of your shell: deletes the block that install.sh added to ~/.zshrc and ~/.bashrc,
# from its start line to its end line, and NOTHING else. The sheets in ~/.convTools stay; delete the folder yourself.
# It touches a file only if it finds exactly one start line and one end line after it. Otherwise it changes nothing.
# The file as it was before is kept in ~/.convTools/backup/.
set -euo pipefail

# Same two lines as in install.sh
BEGIN='#################### CONV TOOLS (start) ####################'
END='#################### CONV TOOLS (end) ######################'

dir=$HOME/.convTools
found=0
for rc in "${ZDOTDIR:-$HOME}/.zshrc" "$HOME/.bashrc"; do
    [[ -f $rc ]] || continue
    b=$(grep -cxF "$BEGIN" "$rc" || true); e=$(grep -cxF "$END" "$rc" || true)
    (( b == 0 && e == 0 )) && continue
    found=1
    bl=$(grep -nxF "$BEGIN" "$rc" | cut -d: -f1 | head -1); el=$(grep -nxF "$END" "$rc" | cut -d: -f1 | head -1)
    if (( b != 1 || e != 1 || bl >= el )); then
        echo "$rc: not touched. It needs one start line and one end line after it; found start: $b (line ${bl:--}), end: $e (line ${el:--})." >&2
        echo "  Delete the block by hand, from the line '$BEGIN' to the line '$END'." >&2
        continue
    fi

    # The rc as it was, in ~/.convTools/backup/; next to the rc only if ~/.convTools is gone already
    name=${rc##*/}
    if [[ -d $dir ]]; then mkdir -p "$dir/backup"; backup=$dir/backup/${name#.}-before-uninstall-$(date +%Y%m%d-%H%M%S)
    else backup=$rc.convtools-backup-$(date +%Y%m%d-%H%M%S); fi
    [[ -e $backup ]] && backup+=.$$   # two runs in the same second keep both backups
    cp -p "$rc" "$backup"
    tmp=$(mktemp)
    # Lines bl..el go; every other line is copied as it is
    awk -v bl="$bl" -v el="$el" 'NR < bl || NR > el' "$rc" > "$tmp"
    # Sanity check before writing: exactly the block's lines are gone
    if (( $(wc -l < "$rc") - $(wc -l < "$tmp") != el - bl + 1 )); then
        echo "$rc: something is wrong, nothing changed." >&2; rm -f "$tmp"; continue
    fi
    # cat > keeps the file itself: a symlink (stow, dotfiles) stays a symlink, permissions stay the same
    cat "$tmp" > "$rc"; rm -f "$tmp"
    echo "$rc: deleted lines $bl-$el (the convTools block). Backup before: $backup"
done

if (( found )); then
    echo "Open a new terminal: the open ones keep the aliases and refs until they close."
    echo "The sheets are still in ~/.convTools. To delete them too:  rm -r ~/.convTools"
    echo "That deletes the backups in ~/.convTools/backup as well: move them out first if you want them."
else
    echo "No convTools block in ~/.zshrc or ~/.bashrc. Nothing changed."
fi
