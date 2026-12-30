a= float(input("entrer un nombre a: "))
b= float(input("entrer le nombre b: "))
c= float(input("rntrer le nombre c: "))

if (a==0) or (b==0) or (c==0):
    print ("nombre nul")
else:
   nb_negatifs= 0

if a<0:
    nb_negatifs+= 1 
if b<0:
    nb_negatifs+= 1
if c<0:
    nb_negatifs+= 1
if nb_negatifs %2 ==0:
    print("possitif")
    
else:
    print("négatif")

