import random

randomNumber  = random.randint(1,10)
score = 10

while True:
    userNumberInput = int(input('Guess the number: '))
    if userNumberInput == randomNumber:
        print("Congratulations you guessed it right! your scoreis : "+str(score))
    else:
        print("better luck nextTime")
        score -=1
        
         