# Contributing

Corrections and improvements are welcome.

## Reporting a mistake

Open an issue with the **Mistake in the notes** template. Give the part and section number so it can be found quickly.

## Changing the notes

1. Fork the repo and create a branch.
2. Edit the Markdown in `parts/`. Each file is one part of the book.
3. Rebuild and check the PDF:

   ```bash
   pip install -r requirements.txt
   python build.py
   ```

   `build.py` stops with an error if a table row has the wrong number of columns.
4. Open a pull request. The **Build PDF** workflow must pass.

## Writing rules

- Plain, short sentences. Explain a term the first time it appears.
- Sample programs must run as written. Say which versions you tested with.
- Don't put `|` inside a table cell; it breaks the table.
- Split long code blocks so they don't run off the page.
- No real company names, credentials or personal data in examples.
