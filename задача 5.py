telefon_s_setyu = False
est_chat = True
est_pochta = False
podderzhka_dostupna = telefon_s_setyu and (est_chat or est_pochta)
print(podderzhka_dostupna)