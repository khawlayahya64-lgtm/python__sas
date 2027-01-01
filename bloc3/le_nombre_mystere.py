secrit = 37
essais = 0

while True:
    nombre= int(input("entrer un nombre: "))
    essais += 1
    if nombre > secrit:
        print("trop grand")
    elif nombre < secrit:
        print("trop petit")
 
    else: 
       if nombre == secrit:
        print(f"bravo, trouvé en {essais} essais")
       break

    
