# Reverse an array without an extra space.
s = ["h", "e" ,"l" ,"l" ,"o"]
n=len(s)
right=0
left=n-1
while right<left:
    if right<left:
        s[right],s[left]=s[left],s[right]
    right+=1
    left-=1    
print(s)    