# Largest Odd Number in a String.

# Problem Statement: Given a string s, representing a large integer, 
# the task is to return the largest-valued odd integer
#  (as a string) that is a substring of the given string s.
# The number returned should not have leading zero's.
#  But the given input string may have leading zero.

s = "534789"
ar=[]
newnum=0
num=0
for d in s:
    ar.append(int(d))
print(ar)    

for i in range(len(ar)):
    for j in range(i+1,len(ar)):
        subarr=ar[i:j+1]
        for digit in subarr:
            num = num * 10 + digit
        if num%2!=0 and num>newnum:
            newnum=num
        num=0  
print(newnum)                