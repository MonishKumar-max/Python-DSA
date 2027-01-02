# Longest Common Prefix

# Problem Statement: Write a function to find the longest common prefix string
# amongst an array of strings.
# If there is no common prefix, return an empty string ""

strs = ["flower", "flow", "flight"]
base=strs[0]
result=''

def func(result):
    for i in range(0,len(base)):
        for word in strs[1:]:
            if i==len(word) or word[i]!=base[i]:
                return result
        result+=base[i]    
output=func(result)
print(output)