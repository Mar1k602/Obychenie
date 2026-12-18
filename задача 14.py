est_mashina_dlya_veshchey = True
est_gruzchik = True
veshey_malo = False
est_telezhka = False
mozhno_pomoch_sestre = (est_mashina_dlya_veshchey and est_gruzchik) or (est_telezhka and veshey_malo)
print(mozhno_pomoch_sestre)