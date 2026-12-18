import random
igrok1 =random.choice(['камень','ножницы','бумага'])
igrok2 =random.choice(['камень','ножницы','бумага'])
print('Игрок 1 :' + igrok1)
print('Игрок 2 :' + igrok2)
# if igrok1 == igrok2:
#     print('Ничья')
# if igrok1 == 'камень' and igrok2 == 'ножницы':
#     print('Игрок 1 победил')
# if igrok1 == 'камень' and igrok2 == 'бумага':
#     print('Игрок 2 победил')
# if igrok2 == 'камень' and igrok1 == 'ножницы':
#     print('Игрок 2 победил')
# if igrok2 == 'камень' and igrok1 == 'бумага':
#     print('Игрок 1 победил')
# if igrok1 == 'ножницы' and igrok2 =='бумага':
#     print('Игрок 1 победил')
# if igrok2 == 'ножницы' and igrok1 =='бумага':
#     print('Игрок 2 победил')
if igrok1 == igrok2:
    print('Ничья')
elif igrok1 == 'ножницы':
    if igrok2 == 'бумага':
        print('Игрок 1 победил')
        print("Ножницы разрезали бумагу")
    else:
        print("""Игрок 2 победил
Камень сломал ножницы""")
elif igrok1 == 'бумага':
    if igrok2 == 'ножницы':
        print('Игрок 2 победил')
        print("Бумагу разрезали ножницы")
    else:
        print("""Игрок 1 победил
Бумага накрыла камень""")
else:
    if igrok2 =='ножницы':
        print("Игрок 1 победил")
        print("Камень сломал ножницы")

    else:
        print("""Игрок 2 победил
Бумага накрыла камень""")