# Episode 41's challenge: what is new since yesterday?
# Compare the address, not the whole row.
yesterday = [("203.0.113.45", 150),
             ("198.51.100.77", 96)]
today = [("203.0.113.45", 212),
         ("198.51.100.77", 96),
         ("203.0.113.9", 41)]

seen = {address for address, tries in yesterday}
for address, tries in today:
    note = "" if address in seen else "new"
    print(f"{address:15}{tries:5}  {note}")
