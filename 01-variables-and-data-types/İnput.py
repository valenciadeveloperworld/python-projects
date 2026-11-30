#Input()= A fonction that promps the user to enter data
#   Returns the entered data as a string

name = input("what is your name ?:") #
age=int(input("How old are you ?")) #input renvoie toujours du texte, donc il faut convertir l age en entier avec int() pour pouvoir lui ajouter 1
age = age+1 
  
print(f"hello {name}!") 
print(f"HAPPY BİRTHDAY to you v{name}")
print(f"you are {age} years old")