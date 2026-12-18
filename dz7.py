status = "доставлен"
oplachen = True

if status =="доставлен" and oplachen:
    print('отзыв можно оставить')
else:
    print('отзыв оставить нельзя')

if not oplachen or status == 'потерян':
    print('заказ требует внимания')
else:
    print('с заказом всё в порядке')