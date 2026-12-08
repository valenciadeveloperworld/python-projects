import math  # essayer d importer cette classe a chaque fois que tu veux faire des calcules

radius = float (input ("Enter the raduis of circle : ") )

circumference = 2 * math.pi * radius

print(f"The circumference is : { round (circumference , 2)} cm") #ici j ai mis le deux pour preciser que je veux deux chiffres apres la virgule
