### Q. Write a Python program to find all the unique words and count
#      the frequency of occurrence from a given list of strings. Use Python set data type.


str = ['you me','me you','me too','you too','me you']

word = (' '.join(str).split())
unique = set(word)

for i in unique:
    print(f'{i} : {word.count(i)}')