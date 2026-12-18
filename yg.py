import random
ohibok = 0
chislo1 = random.randint(2, 9)
chislo2 = random.randint(2, 9)
nomer = 0

while nomer != 10:
    vvod = input(f'{nomer + 1}) Сколько будет {chislo1} * {chislo2}? - ')
    if not vvod.isnumeric():
        continue
    vvod = int(vvod)
    nomer += 1
    if vvod == chislo1 * chislo2:
        print('Правильно')
    else:
        print('Неправильно')
        ohibok = ohibok + 1
    chislo1 = random.randint(2, 9)
    chislo2 = random.randint(2, 9)
print(f'Из {nomer} вопросов, ошибок - {ohibok}')