# mark_it_down

🇬🇧 [English](#-english) · 🇮🇹 [Italiano](#-italiano)

---

## 🇬🇧 English

### Description

A Python script that batch-converts **PDF**, **Word (.docx)** and **PowerPoint (.pptx)** files to Markdown, using Microsoft's [MarkItDown](https://github.com/microsoft/markitdown) library.

### Features

- Only files placed directly inside `file/` are processed (subfolders are ignored).
- Temporary Office files (starting with `~$`) are skipped.
- If a file cannot be converted, the script reports it and moves on to the next one.
- Existing output files are overwritten.
- Exit code is `0` if every file was converted, `1` otherwise.
- Console messages are currently in Italian.

### Tech stack

Python · [MarkItDown](https://github.com/microsoft/markitdown) 0.1.9

### Project structure

```text
mark_it_down.py     # Conversion script
requirements.txt    # Dependencies
file/               # Documents to convert
result/             # Output (created automatically)
LICENSE
```

### Requirements

- Python 3.10 or higher
- The dependencies listed in `requirements.txt`

### Installation and usage

```bash
git clone https://github.com/pierfrancescoblancato/mark_it_down.git
cd mark_it_down

python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate

pip install -r requirements.txt
```

1. Copy the documents you want to convert into the `file/` folder.
2. Run the script:

   ```bash
   python mark_it_down.py
   ```

3. Find the results in the `result/` folder (created automatically).

Output files are named `name_extension.md`. For example, `report.pdf` becomes `report_pdf.md`, so `report.pdf` and `report.docx` never overwrite each other.

### How it works

1. The script looks for PDF, DOCX and PPTX files in `file/`.
2. MarkItDown extracts the text of each one as Markdown.
3. Each result is saved as a UTF-8 file in `result/`.

### Notes and known issues

- Scanned PDFs (images only) contain no extractable text. MarkItDown does not perform OCR on its own, so for these files the script warns that nothing was extracted.
- Conversion quality depends on the structure of the original document. Complex tables and multi-column layouts may come out imperfect.

#### Privacy

The `file/` and `result/` folders are excluded from Git via `.gitignore`, so your documents don't end up in the repository by accident.

### License

Released under the [MIT License](LICENSE).

---

## 🇮🇹 Italiano

### Descrizione

Script Python che converte in blocco file **PDF**, **Word (.docx)** e **PowerPoint (.pptx)** in Markdown, usando la libreria [MarkItDown](https://github.com/microsoft/markitdown) di Microsoft.

### Funzionalità

- Vengono elaborati solo i file direttamente dentro `file/` (le sottocartelle sono ignorate).
- I file temporanei di Office (che iniziano con `~$`) vengono saltati.
- Se un file non si riesce a convertire, lo script lo segnala e prosegue con gli altri.
- I file di output già presenti vengono sovrascritti.
- Codice di uscita `0` se tutti i file sono stati convertiti, `1` altrimenti.
- I messaggi in console sono attualmente in italiano.

### Tecnologie

Python · [MarkItDown](https://github.com/microsoft/markitdown) 0.1.9

### Struttura del progetto

```text
mark_it_down.py     # Script di conversione
requirements.txt    # Dipendenze
file/               # Documenti da convertire
result/             # Risultati (creata automaticamente)
LICENSE
```

### Requisiti

- Python 3.10 o superiore
- Le dipendenze in `requirements.txt`

### Installazione e avvio

```bash
git clone https://github.com/pierfrancescoblancato/mark_it_down.git
cd mark_it_down

python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate

pip install -r requirements.txt
```

1. Copia i documenti da convertire nella cartella `file/`.
2. Avvia lo script:

   ```bash
   python mark_it_down.py
   ```

3. Trovi i risultati nella cartella `result/` (viene creata automaticamente).

I file di output hanno il formato `nome_estensione.md`. Ad esempio `relazione.pdf` diventa `relazione_pdf.md`, così `relazione.pdf` e `relazione.docx` non si sovrascrivono a vicenda.

### Come funziona

1. Lo script cerca i file PDF, DOCX e PPTX in `file/`.
2. MarkItDown estrae il testo di ciascuno in formato Markdown.
3. Ogni risultato viene salvato come file UTF-8 in `result/`.

### Note e problemi noti

- I PDF scansionati (solo immagini) non contengono testo estraibile: MarkItDown non fa OCR da solo, quindi per questi file lo script segnala che non è stato estratto nulla.
- La qualità della conversione dipende dalla struttura del documento originale (tabelle complesse e layout a colonne possono risultare imperfetti).

#### Privacy

Le cartelle `file/` e `result/` sono escluse da Git tramite `.gitignore`, così i tuoi documenti non finiscono per errore nel repository.

### Licenza

Distribuito con [licenza MIT](LICENSE).

---

## Contacts · Contatti

**Pierfrancesco Blancato**

- 📧 Email: [pierfrancescoblancato@gmail.com](mailto:pierfrancescoblancato@gmail.com)
- 💼 LinkedIn: [pierfrancesco-blancato](https://www.linkedin.com/in/pierfrancesco-blancato/)
- 🐙 GitHub: [pierfrancescoblancato](https://github.com/pierfrancescoblancato)
