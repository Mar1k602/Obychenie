import random
a = random.randint(1,10)
b = random.randint(1,10)
rez = a * b
vod = int(input(f'Сколько будет {a} * {b}? - '))
if vod == rez:
    print('Молодец угадал с первой попытки')
if vod != rez:
    while vod != rez:
        vod = int(input(f'Неправильно.Сколько будет {a} * {b}? - '))
    print('Правильно')