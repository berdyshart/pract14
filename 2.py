pairs_amount = int(input())
rus_eng_dict = dict()

for _ in range(pairs_amount):
    line = input().split()
    key, value = line
    rus_eng_dict[key] = value

phrase_to_translate = input().split()

for word in phrase_to_translate:
    try:
        print(rus_eng_dict[word], end=" ")
    except KeyError:
        print(word, end=" ")
