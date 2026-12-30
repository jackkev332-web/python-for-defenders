"""Show what is really inside a zip file."""
import sys
import zipfile

with zipfile.ZipFile(sys.argv[1]) as zf:
    print(sys.argv[1], "holds:")
    for info in zf.infolist():
        name, size = info.filename, info.file_size
        print(f"{name:18}{size:>4} bytes")
    print(len(zf.infolist()), "entries")
