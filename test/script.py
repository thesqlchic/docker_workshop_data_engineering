from pathlib import Path

# cwd means current working directory
current_dir = Path.cwd()
current_file = Path(__file__).name

print(f"Files in {current_dir}:")

#  this is a condition to check and skip the current file and move to the next
for filepath in current_dir.iterdir():
    if filepath.name == current_file:
        continue

    print(f"  - {filepath.name}")

# show the content of the next file
    if filepath.is_file():
        content = filepath.read_text(encoding='utf-8')
        print(f"    Content: {content}")