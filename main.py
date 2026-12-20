from re import findall
from os import listdir
q=listdir('/input')[0]
open('/output/'+q[:-2]+'out','w').write('%d'%sum(map(int,findall(r'took=(\d{1,30})ms',open('/input/'+q).read()))))
