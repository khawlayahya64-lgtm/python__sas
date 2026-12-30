prix= float(input("prix au compteur: "))
heure= int(input("heure(0 à 23): "))


if prix< 0 or heure <0 or heure > 23:
    print( " erreur:prix negitave ou heure invalidé.")
else: 
    if heure>= 20 or heure< 6:
        a_payer= prix*1.5
    else: 
        a_payer= prix 

    print(f"à_payer : {a_payer:.2F} Dh")