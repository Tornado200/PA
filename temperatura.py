import sys

recnik={}
dan=1
suma=0
while 1:
    print("unesi temperaturu za ", dan, ". dan: ")
    temp=input()
    if (temp.isnumeric() == 0):
        break
    recnik[dan]=float(temp)
    dan+=1
for key in recnik:
    suma+=recnik[key]
print("prosecna temperatura je: ", suma/(dan-1))
print(recnik)
print(recnik[key])



