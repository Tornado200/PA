import sys
from math import sqrt

a=sqrt(16)
print(a)

def read_file(filename):
        file=open(filename, 'r')
        content = file.read()
        # print(content)
        file.close()
        return content      


read_file('tekst.txt')
print("Fajl je procitan")
print(read_file('tekst.txt'))

def write_file(filename):
        file=open(filename, 'w')
        file.write("Ovo je novi sadrzaj fajla.\n")
        file.write("Dodajem jos jedan red.\n")
        file.write(read_file('tekst.txt'))
        file.close()

write_file('novi_fajl.txt')
print("Fajl je upisan")
