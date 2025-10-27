import sys
import random

n = []
for i in range(10):
    n.append(random.randint(1,10))
k=0
# print("pogodi broj izmedju 1 i 100")
# while 1:
#     b=input()
#     x=int(b)
#     if x<n:
#         print("broj je veci")
#         k+=1
#     elif x>n:
#         print("broj je manji")
#         k+=1
#     else:
#         print("pogodili ste broj")
#         break
# print("broj pokusaja je: ", k+1)

print(n)
n.sort()
print(n)
n.reverse()
print(n)


