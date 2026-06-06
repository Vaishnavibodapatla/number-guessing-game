import random
random_integer = random.randint(1, 100)

print("Welcome to the Number Guessing Game!")
print("I'm thinking of a number between 1 and 100.")
guess=int(input("enter your guess:"))

if guess>random_integer:
    print("too high")
elif guess<random_integer:
  print("too low")  
else:
   print("you got it")