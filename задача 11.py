est_nalichnye = True
est_karta = True
pin_kod_izvesten = False
pokupka_sostoytsya = (est_karta and pin_kod_izvesten) or est_nalichnye
print(pokupka_sostoytsya)