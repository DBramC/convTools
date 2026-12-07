# The catalog: refs prints it with  awk -F'│' -v k=<kind or empty> -v main=~/.convTools/refs -f catalog.awk refs [local/refs]
# Topic rows (two │, the kinds keys/ref/conv in the middle cell) of both files are merged and sorted:
# keys, ref, ref+conv, commit, conv. Plain refs (k empty) shows keys, ref and commit; refs <kind> only that kind.
# A line starting with "  → " shows only in plain refs. Lines of local/refs that are not topic rows (your
# aliases, notes) come at the end. POSIX awk: gawk, mawk and busybox print the same.
/^  → / && k != "" { next }
NF == 3 && $2 ~ / (keys|ref|conv) / {
    if (k == "" ? ($2 ~ / (keys|ref) / || $1 ~ /^  commit /) : $2 ~ " " k " ") {
        r = $2 ~ / keys / ? 0 : $2 !~ / conv / ? 1 : $2 ~ / ref / ? 2 : $1 ~ /^  commit / ? 3 : 4
        row[r] = row[r] $0 "\n"
    }
    inrows = 1; next
}
FILENAME != main { extra = extra $0 "\n"; next }
!inrows { print; next }
{ after = after $0 "\n" }
END { for (r = 0; r < 5; r++) printf "%s", row[r]; printf "%s%s", after, extra }
