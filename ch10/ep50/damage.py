"""Practice only: someone changes the shop."""
from pathlib import Path

prices = Path("shop") / "prices.csv"
text = prices.read_text(encoding="utf-8")
prices.write_text(text.replace("12.50", "0.50"),
                  encoding="utf-8", newline="\n")
page = Path("shop") / "pay.html"
page.write_text("<h1>Not your page</h1>\n",
                encoding="utf-8", newline="\n")
print("someone got into the practice shop")
print("prices.csv  a price was changed")
print("pay.html    a new page was added")
