#if= Do some code IF some condition is true 
# Else do something else 
# en fait ici cest une condition, du type s, la condition est vraie, on peut executer.


age= int (input ("enter your age:"))

if age >= 100 :
  print ( "you are too old to sign up!")

elif age >= 18 :
  print ("you are now signed up !") 

elif age < 0 :
  print ("You haven't been born yet !")

else :
  print(" you must be 18+ to sign up")

