import random
class romnum():
    def __init__(self):
        self.nr={"1":"I",'2':"II",'3':"III","4":"IV",'5':"V","6":"VI","7":"VII","8":"VIII","9":"IX","10":"X"}
    def quiz(self):
        while(True):
            num,rom=random.choice(list(self.nr.items()))
            print("what is the roman version of ",num)
            qs=input()
            if qs.upper()==rom:
                print("correct answer")
            else:
                print("incorrect answer")
            option=int(input("enter 0 if you want to play again,else enter 1: "))
            if option==1:
                break

f=romnum()
f.quiz()


            