est_produkty = False
est_skovoroda = False
est_kastryulya = True
mozhno_gotovit = est_produkty and (est_kastryulya or est_skovoroda)
print(mozhno_gotovit)
