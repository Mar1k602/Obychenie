import random
b = random.randint(0,100)

c = 1
a = 101
while a != b:
    a = input(f'{c}) Угадай число от 1 до 100 - ')
    if a == 'stop':
        break

    if not a.isnumeric():
        print('это должно быть числом')
        continue

    a = int(a)
    if a > 100 or a < 0:
        print("Число должно быть от 0 до 100")
        continue

    if a > b:
        print('Загаданное число меньше')
        c = c + 1
    elif a < b:
        print('Загаданное число больше')
        c = c + 1
else:
    print(f'Угадал c попытки номер - {c}')