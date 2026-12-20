import glob,re
p,=glob.glob('/input/*')
open('/output'+p[6:-2]+'out','w').write(str(sum(map(int,re.findall('took=(\d+)ms',open(p).read())))))