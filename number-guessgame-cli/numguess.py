import random

print("welcome to Number Guessing Game")


comGuessNum  = random.randint(1,50)
print(comGuessNum)


def userChoice():
  
  while True:
    choiceOfUser = input("Do you wanna play game again press Y for yes and N for no ")
    if choiceOfUser == "Y" or choiceOfUser == "N":
      if choiceOfUser =="Y":
        print("Let's play again")
        break
      elif choiceOfUser == "N": 
        break
    else:
      print("Enter either Y or N in capital")       
  
  return choiceOfUser       

def playAgain(choice):
  while True:
    if choice == "N":
      print("Thanks for playing.")
      exit()
      break
    elif choice == "Y": 
      checkingGame(choseNumber()) 
    else:
      print("Error")  



def choseNumber():
    playerNum = 0
    
    while True:
      try:
        playerNum = float(input("Guess number between 1-50: "))
        if playerNum >= 1 and playerNum <= 50:
          break
        else:
          print("Please guess number between 1 - 50")
      except ValueError:
        print("Please valid number")
        
    return playerNum  


  
def checkingGame(playerGuess):

  
 while True:
        if playerGuess == comGuessNum:
          print("you guessed right")
          break
        
        elif playerGuess < comGuessNum:
             print("Too Low")  
             playerGuess = choseNumber()  
             
        elif playerGuess > comGuessNum:
             print("Too High")
             playerGuess = choseNumber()  
 playAgain(userChoice())             
        
        
        
checkingGame(choseNumber())        




  
    



          
