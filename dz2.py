chas = 12
bilet = True
if chas == 23 or chas <= 6:
    print('ночной тариф')
    noch = True
else:
    print('обычный тариф')
    noch = False
if not bilet or noch:
    print('контролёр будет проверять билет')
else:
    print('контролёр не будет проверять билет')