vozrast = 30
shkolnik = True
subbota = False
if vozrast < 18 or subbota or shkolnik:
    print('занятие бесплатное')
else:
    print('нужен абонемент')
if shkolnik or subbota:
    print('занятие с тренером')
else:
    print('занятие самостоятельное')