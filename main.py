import os, re

text = open("/input/log-timing.in").read()
rows = []
for line in text.splitlines():
    m = re.search(r"route=(\S+).*?ms=(\d+)", line)
    if m:
        rows.append((m.group(1), int(m.group(2))))
rows.sort()
os.makedirs("/output", exist_ok=True)
with open("/output/log-timing.out", "w") as f:
    for route, ms in rows:
        f.write(f"{route} {ms}\n")
