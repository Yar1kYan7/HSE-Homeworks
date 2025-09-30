word = str(input('Введите слово: '))
mid_of_word = len(word) // 2


if len(word) % 2 == 0:
    print(word[mid_of_word - 1:mid_of_word + 1])
else:
    print(word[round(mid_of_word)])


