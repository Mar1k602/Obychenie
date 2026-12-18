vozrast = 13
kartochka = True
dolg = False

if (vozrast >= 12 and vozrast <= 17) and (not dolg):
    print('книгу можно выдать')
else:
    print('книгу не выдадут')

if kartochka and (not dolg):
    print('абонемент можно использовать')
else:
    print('абонемент использовать нельзя')