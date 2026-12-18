# IDC submission helper

An interactive page that helps people who want to contribute data to [NCI Imaging Data Commons (IDC)](https://imaging.datacommons.cancer.gov/) find the route that fits their data, and drafts their first email to IDC.

**Live page:** https://imagingdatacommons.github.io/submission-helper/

It asks up to four questions and names one of these routes: directly to IDC (derived data, or a new collection of pathology slides), through [TCIA](https://www.cancerimagingarchive.net/), suggesting an existing public dataset, talking to IDC first, or not eligible. For the routes that start with an email, a form next to the result drafts the email to support+submissions@canceridc.dev, ready to copy or open in a mail app.

The page sends nothing itself. It has no backend: the answers are kept in the URL (for example `#a-c-n-pc-y`), and the details typed into the form stay in the visitor's browser (`localStorage`).

The rules the page follows are documented in [Contributing data](https://learn.canceridc.dev/contributing-data) in the IDC documentation. When those pages change, check that the page still matches them.

## Files

* `index.html`: the whole page, with its styles and script
* `update_collections.py`: refreshes the list of IDC collection names that the page offers

## Refreshing the collection list

The "IDC collections the results apply to" field offers a static list of collection names from one IDC data release, plus an "Other" option for collections that are not in the list. After each IDC data release, refresh the list:

```bash
python -m venv .venv
.venv/bin/pip install --upgrade idc-index
.venv/bin/python update_collections.py
git diff index.html
```

The script needs Python 3.10 or later, so that pip installs a current idc-index. It replaces the `IDC_V` and `COLLS` constants in `index.html` with the current release and its collection names.

## Publishing

GitHub Pages serves `index.html` from the `main` branch. A push to `main` updates the live page.

## Questions

Email support+submissions@canceridc.dev about contributing data to IDC.

## License

[Apache License 2.0](LICENSE)
