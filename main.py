import glob,re
p,=glob.glob('/input/*')
open(p.replace('in','out'),'w').write(str(sum(map(int,re.findall(r'took=(\d{1,30})ms',open(p).read())))))