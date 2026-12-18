est_nalichnye = False
est_kvitanciya = False
na_karte_dengi = True
est_dostup_v_kabinet = True
voda_oplachena = (est_nalichnye and est_kvitanciya) or (est_dostup_v_kabinet and na_karte_dengi)
print(voda_oplachena)