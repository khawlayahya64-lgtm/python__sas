def factorielle (n):
    resultat=1
    i=1


    while n>=i:
        resultat= resultat*i
        i= i+1


    return resultat
def est_carre_parfait(nombre):
    i=0

    while i*i< nombre:
        i=i+1
    return i*i == nombre 
print(factorielle(5))
print(factorielle(0))
print(est_carre_parfait(49))
print (est_carre_parfait(3))
     