### Q.  Write a Python program to find all the anagrams (same characters in same quantity but in different orders) and group them 
#       together from a given list of strings.

words = ["eat", "tea", "tan", "ate", "nat", "bat"]

groups = {}
for word in words:
    key = ''.join(sorted(word))   # same key for anagrams 
    print(key)
    if key not in groups:
        groups[key] = []
    groups[key].append(word)

print(list(groups.values()))