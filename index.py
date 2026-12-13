with open("aikata-san-index-v3.html", "r", encoding="utf-8") as f:
    src = f.read()

# Check for syntax issues or runtime errors in the script
import re
scripts = re.findall(r"<script>([\s\S]*?)</script>", src)
print("Script blocks:", len(scripts))
for i, s in enumerate(scripts):
    # Check escaped newlines or invalid characters
    print(f"Block {i} length:", len(s))
    # Look for any literal newline inside double/single quoted strings
    lines = s.splitlines()
    for idx, line in enumerate(lines, 1):
        # Simple check for unescaped newline inside quotes or syntax issues
        pass