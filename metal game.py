import random


score=0
while True:
    num1=random.randint(1,20)
    num2=random.randint(1,9)
    c=random.choice(["+","-","x"])
    print(str(num1)+c+str(num2))

    if c=="-":
        ans=num1-num2
    if c=="x":
        ans=num1*num2
    if c=="+":
        ans=num1+num2
    userinput=input("answer or exit?")
    if userinput=="exit":
        break
    if int(userinput)==ans: #userinput=str ans=num
        print("Correct!")
        score+=1
        print("Current score:"+str(score))
    else:
        print("wrong")
        score-=1
        print("Current score:"+str(score))
#the correct ans of 
