s1="RULES"
s2="LESRT"
n=len(s1)

for i in range(n):
    if s1[i] not in s2:
        print("It is not an anagram")
        break
    elif i==n-1:
        print("It is an anagram")
    else:
        continue
