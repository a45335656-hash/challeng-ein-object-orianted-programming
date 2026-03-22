import random
class fruitquiz():
    def __init__(self):
        self.fruits={'apple':'red','banana':'yellow','orange':'orange','watermelon':'green','pomogranate':'red'}
    def quiz(self):
        while (True):
            fruit,colour=random.choice(list(self.fruits.items()))
            print("what is the colour of",fruit)
            useranswer=input().lower()
            if useranswer==colour:
             print("correct answer")
            else:
             print("wrong answer")
            restart=input("do you want to play again(yes/no)")
            if restart=="no":
               break
ob=fruitquiz()
print("welcome to fruit quiz")
ob.quiz()

    