volume= float(input("volume en  m³: "))

if volume<0 :
     print("erreur: volume négatif")
elif volume<= 6:
     total= volume*2
     print(f"à payer: {total: 2f}Dh")
elif volume<= 20:
     total=6*2 + (volume- 6)*5
     print(f"à payer: {total:.2f} dh")
else: 
     total= 6*2 + 14*5 +( volume-20)*8
     print(f"à payer: {total:.2f} dh")
           

