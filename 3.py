pairs_amount = int(input())
dictionary = {}

for _ in range(pairs_amount):
    line = input().strip().split()
    key, value = line
    dictionary[key] = value

word = input()

try:
    print(dictionary[word])
except KeyError:
    print(word)
