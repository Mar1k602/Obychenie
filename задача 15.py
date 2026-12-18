est_kran = True
butylka_v_sumke = False
est_hleb = False
buterbrod_v_sumke = True
piknik_sostoytsya = (est_kran or butylka_v_sumke) and (est_hleb or buterbrod_v_sumke)
print(piknik_sostoytsya)