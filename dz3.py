vozrast = 13
alergiya = True
if vozrast >= 7 and vozrast <= 16:
    print('в лагерь можно')
else:
    print('в лагерь нельзя')
if vozrast <= 10 or alergiya == True:
    print('меню специальное')
else:
    print('меню обычное')