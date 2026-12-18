est_bilet = True
est_karta = True
na_karte_dengi = False
mozhno_uehat = est_bilet or (est_karta and na_karte_dengi)
print(mozhno_uehat)