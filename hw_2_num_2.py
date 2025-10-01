boys_names = []
girls_names = []


print('Заполните списки для мужчин и женщин.')
while True:
    boy = input('Введите мужское имя (Peter, Alex, John, Arthur, Richard, Michael) или "end": ')
    boys_names.append(boy)
    if boy == 'end':
        break
while True:
    girl = input('Введите женское имя (Kate, Liza, Kira, Emma, Trisha) или "end": ')
    girls_names.append(girl)
    if girl == 'end':
        break


if len(boys_names) == len(girls_names):
    str_1 = sorted(boys_names)[0] + ' и ' + sorted(girls_names)[0]
    str_2 = sorted(boys_names)[1] + ' и ' + sorted(girls_names)[1]
    str_3 = sorted(boys_names)[2] + ' и ' + sorted(girls_names)[2]
    str_4 = sorted(boys_names)[3] + ' и ' + sorted(girls_names)[3]
    str_5 = sorted(boys_names)[4] + ' и ' + sorted(girls_names)[4]
    print('Идеальные пары: ', str_1, str_2, str_3, str_4, str_5, sep='\n')
else:
    print('Внимание! Кто-то может остаться бех пары!')


