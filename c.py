#dont run the code.
#dond use Ai if you dont need to do.
from time import sleep 

print("close the code please...")

num = 3
while num > 0:
    sleep(3)      
    print(num)
    num = num - 1

head = [67, 84, 70, 123] 
foot = 125         

middle_encoded = [50, 51, 55, 55, 87, 54, 55, 92, 78, 88, 79, 127, 129, 125, 129, 137]
keys =           [1,  2,  3,  4,  5,  6,  7,  8,  9,  10, 11,  12,  13,  14,  15,  16]

middle = ""
i = 0
while i < len(middle_encoded):
    val = middle_encoded[i] - keys[i]
    if 32 <= val <= 126:
        middle += chr(val)
    else:
        middle += "?"
    i += 1

flag = "".join(chr(x) for x in head) + middle + chr(foot)

print(flag)   # هذا السطر يطبع الـ flag