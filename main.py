import os,re
n=os.listdir("/input")[0]
s=sum(map(int,re.findall(r"took=(\d+)ms",open("/input/"+n).read())))
os.makedirs("/output",exist_ok=True)
open("/output/"+n[:-3]+".out","w").write(str(s)+"\n")





