items_amount = int(input())
dictionary = {}

for _ in range(items_amount):
    data = input().split()
    value = data[0]

    for key in data[1:]:
        dictionary[key] = value

item = input()
print(dictionary[item])
