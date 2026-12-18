import random

princessa = random.choice(['прекрасная', 'ужасная'])
pogoda = random.choice(['ясная', 'дождливая'])
ludoed = random.choice(['не очень голоден', 'очень голоден'])

if princessa == 'прекрасная':
    b1 = True
else:
    b1 = False

if pogoda == 'ясная':
    b2 = True
else:
    b2 = False

if ludoed == 'очень голоден':
    b3 = True
else:
    b3 = False

a = ""
lud = b3 or b1
gul = b2 or b1
d = 'Но ей навстречу попался людоед.'
if gul == True:
    gul1 = ''
else:
    gul1 = 'не'
if gul1 == 'не':
    a = 'Она была ужасная и по этому ей было лень'
if ludoed == 'очень голоден':
    c = f'и по этому он залез к ней в башню и больше никто не видел эту {princessa} принцессу.'
    d = 'Но у людоеда были други планы. '
else:
    if lud == True:
        c = f'но принцесса была настолько прекрасна что ее не сьесть просто грех.Жалко конечно эту {princessa} принцессу...'
    else:
        c = 'принцессы было лень идти гулять а людоеду идти кушать.Жаль их обоих...'
print(f'Принцесса была {princessa}')
print(f'Погода была {pogoda}')
print(f'Принцесса {gul1} пошла гулять. {a}')
print(f'{d}. Он был {ludoed},{c}')