import sys
spis = [i for i in range(-900,1225) if sys.getrefcount(i) > 2]
print(spis)