# -*- coding: utf-8 -*-
"""Assemble all HTML parts into final file."""
import os

parts_dir = r"C:\Users\ROG\diabetes_agent\build_parts"
output = "C:\\Users\\ROG\\diabetes_agent\\AI\u533b\u7597MBA\u8bfe\u7a0b.html"

order = ["head.html", "ch1.html", "ch2.html", "ch3.html", "ch4.html", "ch5.html", "ch6.html", "supplement.html", "footer.html"]

html = ""
for part in order:
    path = os.path.join(parts_dir, part)
    if not os.path.exists(path):
        print(f"MISSING: {part}")
        continue
    with open(path, "r", encoding="utf-8") as f:
        content = f.read()
    html += content
    size = len(content.encode("utf-8"))
    print(f"  {part}: {size:,} bytes")

with open(output, "w", encoding="utf-8") as f:
    f.write(html)

total = len(html.encode("utf-8"))
pages_est = total // 2500  # rough estimate
print(f"\nTotal: {total:,} bytes ({total/1024:.1f} KB)")
print(f"Estimated pages: ~{pages_est}")
print(f"Output: {output}")
