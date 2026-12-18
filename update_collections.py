"""Refresh the list of IDC collection names in index.html.

Replaces the IDC_V and COLLS constants in index.html with the current IDC
data release and the names of its collections, taken from idc-index.
"""

import pathlib
import re
import sys

from idc_index import IDCClient

client = IDCClient()
client.fetch_index("collections_index")
names = client.sql_query(
    "SELECT collection_name FROM collections_index ORDER BY lower(collection_name)"
)["collection_name"].tolist()
version = client.get_idc_version()

bad = [n for n in names if "'" in n or "|" in n or "\\" in n]
if bad:
    sys.exit(f"Collection names that cannot go into the list as is: {bad}")

page = pathlib.Path(__file__).with_name("index.html")
text = page.read_text(encoding="utf-8")
text, n_version = re.subn(r"const IDC_V = '[^']*';", f"const IDC_V = '{version}';", text)
text, n_colls = re.subn(
    r"const COLLS = '[^']*'\.split\('\|'\);",
    lambda m: "const COLLS = '" + "|".join(names) + "'.split('|');",
    text,
)
if n_version != 1 or n_colls != 1:
    sys.exit("Could not find the IDC_V and COLLS constants in index.html")

page.write_text(text, encoding="utf-8")
print(f"{len(names)} collections from IDC {version} written to {page.name}")
