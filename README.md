# eclass-lesson-factory

Αυτοματοποιημένο αποθετήριο (repository) για τη δημιουργία, τυποποίηση και δημοσίευση εκπαιδευτικού υλικού στο **Open eClass** (Τεχνολογία Α΄, Β΄, Γ΄ Γυμνασίου, Πληροφορική και άλλα μαθήματα).

## Δομή Αποθετηρίου

```text
eclass-lesson-factory/
├── config/
│   └── course.yaml              # Κεντρικές ρυθμίσεις μαθήματος, κωδικού eClass & ενοτήτων
├── docs/
│   ├── playbook-metaforas-mathimaton-ai.md  # Οδηγός μεταφοράς σε νέο AI project + 7 Prompts
│   └── eclass-html-rules.md                 # Κανόνες συμβατότητας Open eClass (HTMLPurifier)
├── templates/
│   ├── homepage-eclass.html     # Πρότυπο HTML αρχικής σελίδας μαθήματος
│   └── unit-eclass.html         # Πρότυπο HTML ενότητας με ενσωματωμένα GIF, Infographic & αρχεία
├── scripts/
│   ├── 01_generate_eclass_html.py   # Παράγει έτοιμο HTML αρχικής σελίδας & ενοτήτων από το course.yaml
│   ├── 02_pack_eclass_zip.py        # Ελέγχει ονοματολογία & πακετάρει το .zip για τα Έγγραφα eClass
│   └── 03_convert_pptx_to_eclass.py # Μετατρέπει .pptx -> .pdf + αργό _eclass.gif (3.5s/διαφάνεια)
├── sources/                     # Πηγές μαθήματος (Markdown, PDF, YAML)
└── dist/                        # Έτοιμα παραδοτέα (δεν ανεβαίνουν στο Git)
```

## Γρήγορη Εκκίνηση

1. **Επεξεργαστείτε το `config/course.yaml`:** Συμπληρώστε το σχολείο, το σχολικό έτος, τον τίτλο του μαθήματος, τον **10ψήφιο κωδικό eClass** (από το URL `https://eclass.sch.gr/courses/<KODIKOS>/`), τον ριζικό φάκελο και τη λίστα των ενοτήτων.
2. **Παραγωγή HTML για το eClass:**
   ```bash
   python3 scripts/01_generate_eclass_html.py
   ```
   Το script παράγει στο `dist/html/` το `homepage.html` και ένα `unit_<id>.html` για κάθε ενότητα, έτοιμα για επικόλληση στον επεξεργαστή Πηγαίου Κώδικα (`<>`) του Open eClass.
3. **Μετατροπή παρουσιάσεων `.pptx` σε PDF & GIF (προαιρετικά):**
   ```bash
   python3 scripts/03_convert_pptx_to_eclass.py /diadromi/pros/pptx
   ```
   *(Απαιτεί `libreoffice`, `pdftoppm` και `Pillow`.)*
4. **Πακετάρισμα υλικού για τα Έγγραφα eClass:**
   ```bash
   python3 scripts/02_pack_eclass_zip.py
   ```

## Προαπαιτούμενα

- Python 3.10+ (`pyyaml`, `pillow`)
- Προαιρετικά για μετατροπή παρουσιάσεων: `LibreOffice` (headless) και `poppler-utils` (`pdftoppm`)

## Ανανέωση σε Νέο Μάθημα με AI

Δείτε το αρχείο `docs/playbook-metaforas-mathimaton-ai.md` για την πλήρη αλυσίδα των **7 Prompts** και τις μεταβλητές προσαρμογής (`[ΜΑΘΗΜΑ_ΤΑΞΗ]`, `[ΚΩΔΙΚΟΣ_ECLASS]`, `[ΜΕΘΟΔΟΣ_ΔΙΔΑΣΚΑΛΙΑΣ]` κ.λπ.).
