import random


number1=[0,1,2,3,4,5]
Wallet=0
limit=0

Loop=True

def win():
            global Wallet
            global limit
            Wallet+=int(1000)
            limit+=1
            print("You win") 
            print("Your current account is ",Wallet,"Naira")

def lose():
               global Wallet
               global limit
               limit+=1
               print("You lose") 
               print("Your current account is ",Wallet,"Naira")
                         
def number_does_not_exist():
               print('This number does not exit,Choose between 1 to 5')
               print("Your current account is ",Wallet,"Naira")

def Game():
      while Loop:
            Start_Game()
             


try:
   def Start_Game():
        global limit
        global Wallet 
        global number1
        global Loop
        while Loop:
             if limit < 2:
                 User=input("Enter any number between 1-5 :")
                 if (int(User)) not in number1:
                    number_does_not_exist()
                 else:
                      a=random.choice(number1)
                      c=int(a)
                      if int(User)==c:
                           win()
                           print('you won')
                      else:
                           lose()
                           print("The anwser was "+str(a))
                           print('you lose')
             else:
                      print("You have used your 10 trials,Your current account is ",Wallet,"Naira")
                      Loop=False
                      n=input("Write New game to continue:").lower()
                      if n=='new game':
                          Loop=True
                          limit=0
                          Game()
                      else:
                           pass  
               
   Start_Game()     
except ValueError:
        print("Invalid input. Try again")
        Game()

 
 
 

