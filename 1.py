dictionary = dict()
words = input().split()

for word in words:
    if word in dictionary:
        dictionary[word] += 1
    else:
        dictionary[word] = 1

sorted_dict = sorted(dictionary.items(), key=lambda x: -x[1])
print(*[key for key, val in sorted_dict], sep='\n')
