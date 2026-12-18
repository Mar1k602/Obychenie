a = int(input("Сколько вы хотите съесть вишен - "))
if a % 100 == 11:
    print(f'Вы съели {a} вишен')
elif a % 100 >= 12 and a % 100 <= 14:
    print(f'Вы съели {a} вишен')
elif  a % 10 == 1 :
    print(f'Вы съели {a} вишню')
elif a % 10 >= 2 and a % 10 <= 4:
    print(f'Вы съели {a} вишни')
else:
    print(f'Вы съели {a} вишен')