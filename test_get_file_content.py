from functions.get_file_content import get_file_content
from config import MAX_CHARS

print()
content = get_file_content("calculator", "lorem.txt")

print("was lorem.txt truncated:", len(content) > MAX_CHARS)
print("truncation message:", content[-80:])
print()

print(get_file_content("calculator", "main.py"))
print()

print(get_file_content("calculator", "pkg/calculator.py"))
print()

print(get_file_content("calculator", "/bin/cat"))
print()

print(get_file_content("calculator", "pkg/does_not_exist.py"))
print()
