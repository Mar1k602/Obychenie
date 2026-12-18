opozdal = False
minutes = 5
zvonok = False

if minutes < 10 and opozdal:
    print('учитель ждёт')
else:
    print('учитель не ждёт')

if not opozdal or zvonok:
    print('замечания не будет')
else:
    print('будет замечание')