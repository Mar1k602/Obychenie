proekt_gotov = False
est_prezentaciya = False
est_video = True
proekt_prinyat = proekt_gotov and (est_prezentaciya or est_video)
print(proekt_prinyat)