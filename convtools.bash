# convTools for bash. The block that install.sh adds to ~/.bashrc sources this file, so a
# `git -C ~/.convTools pull` updates it. Change nothing here: your own settings go in ~/.bashrc.

# Path of a sheet under ~/.convTools: local/ first, then the folder of its kind
_refpath() {
    local s
    for s in local keys ref conv rules; do
        [[ -f ~/.convTools/$s/$1 ]] && { printf '%s\n' "$s/$1"; return; }
    done
    return 1
}

# Prints sheets: the alias of every sheet calls it
_refcat() {
    local r f rc=0
    for r; do
        if f=$(_refpath "$r"); then cat ~/.convTools/"$f"; echo; else echo "no $r in ~/.convTools" >&2; rc=1; fi
    done
    return $rc
}

# Every sheet (a file without a dot in its name) is an alias; refs is a function
for _f in ~/.convTools/{keys,ref,conv,rules,local}/*; do
    _r=${_f##*/}
    if [[ -f $_f && $_r != refs && $_r != *.* ]]; then alias "$_r=_refcat $_r"; fi
done; unset _f _r

refs() {
    local d=~/.convTools
    if (( ! $# )) || [[ $# == 1 && $1 =~ ^(keys|ref|conv)$ ]]; then
        # Catalog from the top of the screen, prompt right under it. kitty's \e[22J pushes the old screen into scrollback, clear -x would drop it
        if [[ $TERM == xterm-kitty ]]; then printf '\e[H\e[22J'; else clear -x; fi
        local cat=("$d/refs"); [[ -f $d/local/refs ]] && cat+=("$d/local/refs")
        awk -F'│' -v k="$1" -v main="$d/refs" -f "$d/catalog.awk" "${cat[@]}"
        return
    fi
    local r f files=()
    for r; do
        if f=$(_refpath "$r"); then files+=("$f"); else echo "refs: no $r in ~/.convTools" >&2; fi
    done
    (( ${#files[@]} )) || return 1
    # Each sheet a page of less (:n / :p). -c paints from the top, in case the window manager resizes the window after less has drawn it
    local lessprompt='%f?m (%i/%m) | \:n next | \:p previous.?e (END).'
    if command -v kitty >/dev/null; then
        kitty --detach --directory "$d" --title "${files[*]}" less -c -Ps"$lessprompt" "${files[@]}"
    else
        (cd "$d" && less -c -Ps"$lessprompt" "${files[@]}")
    fi
}
