import os,re
r=[(a,int(b))for a,b in re.findall(r"route=(\S+).*?ms=(\d+)",open("/input/log-timing.in").read())]
os.makedirs("/output",exist_ok=True)
open("/output/log-timing.out","w").write("".join(f"{a} {b}\n"for a,b in sorted(r)))




