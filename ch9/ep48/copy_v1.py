"""Back up the incidents database, first try."""
import shutil
import sqlite3

shutil.copy("incidents.db", "backup.db")

db = sqlite3.connect("backup.db")
print("checking backup.db")
check = "PRAGMA integrity_check"
result = db.execute(check).fetchone()[0]
print("integrity check:", result)
if result == "ok":
    query = "SELECT COUNT(*) FROM attempts"
    total = db.execute(query).fetchone()[0]
    print("backup OK:", total, "incidents")
db.close()
