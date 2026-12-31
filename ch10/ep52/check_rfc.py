"""Compare with the test values printed in RFC 6238."""
from codes import SECRET, code

# seconds: the standard's 8 digits (SHA-1, this test key)
TESTS = {59: "94287082", 1111111109: "07081804",
         1234567890: "89005924", 2000000000: "69279037"}

print("seconds      ours     the standard's last 6")
for seconds, printed in TESTS.items():
    ours = code(SECRET, seconds // 30)
    last = printed[-6:]
    same = "same" if ours == last else "DIFFERENT"
    print(f"{seconds:<12} {ours}   {last}  {same}")
