import re,os
E=os.getenv
n=os.listdir(p:=E('MAKEFUN_INPUT_DIR','/input'))[0]
open(E('MAKEFUN_OUTPUT_DIR','/output')+'/'+n[:-2]+'out','w').write(str(sum(map(int,re.findall(r'took=(\d{1,30})ms',open(p+'/'+n).read())))))