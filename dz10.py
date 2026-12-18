vozrast = 12
shkolnik = True
ponedelnik = True

if ponedelnik and (shkolnik or vozrast < 7):
    print('вход свободный')
else:
    print('нужен билет')

if shkolnik or vozrast >= 12:
    print('аудиогид включён')
else:
    print('аудиогид не нужен')