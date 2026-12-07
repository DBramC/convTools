# convTools

Cheat sheets για το terminal, για δουλειά DevOps: Docker, Kubernetes, git, δίκτυα, Terraform, Ansible και άλλα. Κάθε sheet είναι ένα αρχείο απλού κειμένου, και κάθε αρχείο είναι μια εντολή που το τυπώνει. Ξεχνάς ένα flag, γράφεις `dockerref`, και η απάντηση είναι στην οθόνη, δίπλα στη δουλειά σου.

```
$ dockerref
DOCKER · εντολές

  Όλα: dockerRules
  image = το καλούπι (build)   container = ένα που τρέχει (run)

┌──────────────────────────────────┬────────────────────────────────────┐
│ Εντολή                           │ Τι κάνει                           │
├──────────────────────────────────┼────────────────────────────────────┤
│ docker build -t app:1.0 .        │ φτιάξε image από το Dockerfile εδώ │
│ docker logs -f web               │ τα logs, ζωντανά                   │
…
```

Τα sheets βοηθούν να μάθεις και να θυμηθείς, δεν είναι η μόνη πηγή: κάθε μεγάλο sheet τελειώνει με το πού θα διαβάσεις περισσότερα.

Δουλεύει σε κάθε Linux με zsh ή bash, και θέλει μόνο `cat`, `awk` και `less`. Με [kitty](https://sw.kovidgoyal.net/kitty/), το `refs <sheet>` ανοίγει νέο παράθυρο.

## Εντολές

```
<θέμα><είδος> [<θέμα><είδος>]…   τύπωσε sheets εδώ:          dockerref gitRules
refs                             ο κατάλογος: κάθε θέμα και τα είδη του
refs keys | refs ref | refs conv μόνο τα θέματα αυτού του είδους
refs <θέμα><είδος>…              άνοιξε sheets σε νέο terminal, σε less (:n επόμενο, :p προηγούμενο, q)
```

## Είδη

Το όνομα ενός sheet είναι θέμα και είδος: `docker` + `ref` = `dockerref`.

| Είδος | Φάκελος | Τι είναι | Παραδείγματα |
|---|---|---|---|
| `keys` | [`keys/`](keys) | σύντομο: τα πλήκτρα ενός προγράμματος | `termkeys`, `vimkeys`, `k9skeys` |
| `ref` | [`ref/`](ref) | σύντομο: οι εντολές ενός εργαλείου | `dockerref`, `gitref`, `kubectlref` |
| `conv` | [`conv/`](conv) | σύντομο: γνώση, οι έννοιες και τα λάθη που πρέπει να αναγνωρίζεις | `netconv`, `yamlconv`, `commitconv` |
| `Rules` | [`rules/`](rules) | μεγάλο: όλα για το θέμα | `dockerRules`, `k8sRules` |

Τα σύντομα χωράνε σε μία οθόνη. Κάθε θέμα έχει ένα `Rules` sheet, και κάθε sheet λέει ποια να διαβάσεις μετά. Ο κατάλογος, `refs`, είναι στη ρίζα μαζί με τα docs και τα scripts.

## Εγκατάσταση

```bash
git clone https://github.com/DBramC/convTools ~/.convTools               # αγγλικά
git clone -b greek https://github.com/DBramC/convTools ~/.convTools      # ελληνικά
~/.convTools/install.sh
```

Άνοιξε νέο terminal και γράψε `refs`. Ενημέρωση με `git -C ~/.convTools pull`.

| Branch | Γλώσσα |
|---|---|
| `main` | αγγλικά |
| `greek` | ελληνικά, με τους τεχνικούς όρους στα αγγλικά |

## Scripts

| Αρχείο | Τι κάνει |
|---|---|
| `install.sh` | Προσθέτει ένα σημαδεμένο block στο τέλος του `~/.zshrc` ή του `~/.bashrc` (`install.sh bash` για να διαλέξεις). Το block μόνο κάνει source το `convtools.zsh` ή το `convtools.bash`, οπότε ένα `git pull` ενημερώνει τα πάντα. Κρατάει πρώτα αντίγραφο, και δεν κάνει τίποτα αν το block είναι ήδη εκεί. |
| `uninstall.sh` | Σβήνει αυτό το block και τίποτα άλλο, από τη γραμμή αρχής ως τη γραμμή τέλους, αφού κρατήσει αντίγραφο. Αν το block φαίνεται χαλασμένο, δεν αλλάζει τίποτα και σου το λέει. Τα sheets μένουν στο `~/.convTools`. |
| `convtools.zsh`, `convtools.bash` | Κάνουν κάθε sheet alias, και ορίζουν την εντολή `refs`. |
| `catalog.awk` | Ταξινομεί και φιλτράρει τον κατάλογο για το `refs`. |
| `check.py` | Ελέγχει κάθε sheet με βάση το `convRules.md`. Θέλει Python 3, μόνο αν γράφεις sheets. |

## Τα δικά σου sheets

Βάλ' τα στο `~/.convTools/local/`, που το αγνοεί το git: γίνονται aliases όπως τα άλλα, ένα sheet εκεί κερδίζει ένα του repo με το ίδιο όνομα, και το `git pull` δεν τα αγγίζει ποτέ. Οι γραμμές του `local/refs` μπαίνουν στον κατάλογο.

## Συνεισφορά

Τα sheets ακολουθούν το **`convRules.md`** (στα ελληνικά: [`greekconvRules.md`](greekconvRules.md)): ονόματα, το layout κάθε είδους, πίνακες, και τον κατάλογο. Το διαβάζουν και οι agents, οπότε ένα sheet γραμμένο με το χέρι και ένα γραμμένο από agent μοιάζουν ίδια. Τρέξε `python3 check.py` πριν από ένα pull request: πρέπει να τυπώσει `OK`.

Θέλεις άλλη μορφή για το δικό σου αντίγραφο; Άλλαξε το `convRules.md`, και τους ίδιους αριθμούς ή λέξεις στο `check.py`.

Θέλεις τα sheets σε άλλη γλώσσα; Γίνεται νέο branch, με το δικό του `<language>convRules.md`: τα βήματα είναι στο [`AGENTS.md`](AGENTS.md).

**Δουλεύεις με AI agent;** Το [`AGENTS.md`](AGENTS.md) του λέει πώς να προσθέσει ή να αφαιρέσει ένα θέμα, πώς να ελέγξει πρώτα τις εντολές στο μηχάνημα, και πώς τα δύο branches μένουν συγχρονισμένα.

## Άδεια

[MIT](LICENSE.md)
