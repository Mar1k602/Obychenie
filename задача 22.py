biblioteka_zakryta = True
est_chitatelskiy_bilet = True
est_dengi_na_zalog = False
mozhno_vzyat_knigu = (not biblioteka_zakryta) and (est_chitatelskiy_bilet or est_dengi_na_zalog)
print(mozhno_vzyat_knigu)
