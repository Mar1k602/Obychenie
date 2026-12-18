dozhd = False
veter = True
if dozhd and veter:
    print('прогулка отменена')
    progulka = False
else:
    print('прогулка состоится')
    progulka = True

if (dozhd or veter) and progulka:
    print('куртка обязательна')
else:
    print('куртка не нужна')