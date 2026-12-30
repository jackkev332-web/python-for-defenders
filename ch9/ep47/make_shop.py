"""Make the practice shop folder to back up."""
from pathlib import Path

FILES = {
    "index.html": "<h1>Practice shop</h1>\n",
    "prices.csv": "item,price\nmug,12.50\nposter,8.00\n",
    "data/orders.csv": "id,item\n1001,mug\n1002,pen\n",
}

for name, text in FILES.items():
    path = Path("shop") / name
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8", newline="\n")
print("made the shop folder:", len(FILES), "files")
