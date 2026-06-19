import random 


x=(random.randint(1,100))

print("welcome to the geussing game")
print("you have to guess a number from 1 to 100")
while True:
    try:
        nc = int(input("enter the number you would like to guess "))
    except ValueError:
        print("please enter a right number")
    else:
        if x==nc: 
          print ("congrats you got the number right")
          break
         
        elif nc > x:
          print("the number you entered is bigger")
    
        
        elif nc < x:
          print("the number you entered is smaller")
    

print("congrats on winning")
