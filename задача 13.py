sovet_soglasilsya = True
est_prikaz_senata = False
est_polnoe_snaryazhenie = False
v_kazne_dengi_na_snaryazhenie = True
pohod_vozmozhen = (sovet_soglasilsya or est_prikaz_senata) and (v_kazne_dengi_na_snaryazhenie or est_polnoe_snaryazhenie)
print (pohod_vozmozhen)