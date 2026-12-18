temp = 24
solnce = False
veter = True

if temp >= 20 and not veter:
    print('бассейн открыт')
else:
    print('бассейн закрыт')

if temp >= 22 and solnce:
    print('вода не требует нагрева')
else:
    print('воду подогревают')

if veter or not solnce:
    print('ветрозащитный костюм обязателен')
else:
    print('ветрозащитный костюм не нужен')