
file = open('template/source/tst.in')

try:
    file.readlines()    
finally:
    file.close()