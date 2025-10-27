import sys
import random
import string
def petti():
    print("ovo je funkcija iz peti.py")


lista=[]
lista.append(1)
lista.append(2)
print(lista)
x=random.randint(1,10)
lista.append(x)
print(lista)
nova_lista=[]
for i in range(10):
    a=random.randint(1,100)
    nova_lista.append(a)
print(nova_lista)
nova_lista.sort()
print(nova_lista)
a=""
b=""
while 1:
    a=input("papir, kamen, makaze: ")
    b=input("papir, kamen, makaze: ")
    if(a=="izadji" or b=="izadji"):
        break
    if a==b:
        print("nereseno")
    elif (a=="papir" and b=="kamen"):
        print("pobednik je a")
    else:
        print("pobednik je b")
