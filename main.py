import os as O,re
n,=O.listdir('/input')
open('/output/'+n[:-2]+'out','w').write(str(sum(map(int,re.findall(rb'took=(\d{1,30})ms',open('/input/'+n,'rb').read())))))