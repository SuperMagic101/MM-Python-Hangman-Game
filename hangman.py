import turtle
turtle.getscreen()
turt = turtle.Turtle()
print("Welcome to Python Hangman! Here are some basic rules. You have to correctly guess the letters in the word. You have 9 incorrect guesses before you lose. With every incorrect guess, Stickman Bob gets another body part in the Turtle window! If you think you know the word, try guessing it. Good luck! P.S. The words are all animals. \n")
def drawbodyparts(parts):

  if parts == 0:
    turt.reset()
    turt.penup()
    turt.goto(-60, -70)
    turt.pendown()
    turt.forward(20)
    turt.backward(10)
    turt.left(90)
    turt.forward(120)
    turt.penup()
    turt.goto(0,50)
    turt.pendown()
    turt.circle(25, 180.0)
    
  elif parts == 1:
    #head
    turt.left(90)
    turt.penup()
    turt.goto(0,10)
    turt.pendown()
    turt.circle(20)
  elif parts == 2:
    #body
    turt.right(90)
    turt.forward(65)
  elif parts == 3:
    #right arm
    turt.backward(50)
    turt.left(135)
    turt.forward(30)
  elif parts == 4:
    #left arm
    turt.backward(30)
    turt.left(90)
    turt.forward(30)
  elif parts == 5:
    #right leg
    turt.backward(30)
    turt.left(135)
    turt.forward(50)
    turt.left(45)
    turt.forward(50)
  elif parts == 6:
    #left leg
    turt.backward(50)
    turt.right(90)
    turt.forward(50)
    turt.right(135)
  elif parts == 7:
    #right eye
    turt.penup()
    turt.goto(10, 35)
    turt.pendown()
    turt.dot(5)
  elif parts == 8:
    #left eye
    turt.penup()
    turt.goto(-10, 35)
    turt.pendown()
    turt.dot(5)
  elif parts == 9:
    #mouth    
    turt.penup()
    turt.goto(7, 17)
    turt.pendown()
    turt.circle(7, 180)
    
import random
wordlist = ["chicken", "horse", "armadillo", "snake", "butterfly", "hummingbird", "beetle", "squirrel", "monkey", "eagle", "falcon", "gecko", "jellyfish", "shark", "rabbit"]

def guessing(guessedletter):
  count = 1
  count2 = length
  global bodyparts
  global tries
  while count2 > 0 and tries > 0:
    global word
    if guessedletter == word:
      print("\nYou've won!")
      playagain = input("\nWould you like to play again? Y/N: ")
      if playagain == "Y" or 'y':
        playhangman()
      else:
        print("Thanks for playing!")
        return


    if guessedletter not in guessedletters:
      guessedletters.append(guessedletter)

      for letters in word[0:length]:
        count = 0
        for i in guessedletters:
          if i == letters:
            print(i, end=" ")
            count = count + 1
            count2 = count2 - 1
        if count == 0:
          print('_ ', end='')
      if guessedletter not in word:
        bodyparts = bodyparts + 1
        drawbodyparts(bodyparts)
        tries = tries - 1
        print("\nYou have " + str(tries) + " tries left.")
        if tries == 0:
          print(word)
          playagain = input("You lost! Would you like to play again with a new word? Y/N:")
          if playagain == "Y" or 'y':
            playhangman()
          else:
            print("\nThanks for playing!")
            return
      
      count = 0
      for letters in word[0:length]:
        if letters in guessedletters:
          count = count + 1
      if count == length - 1:
        print("\nYou've won!")
        playagain = input("\nWould you like to play again? Y/N: ")
        if playagain == "Y" or 'y':
          playhangman()
        else:
          print("Thanks for playing!")
          return
      else:
        guess = input("\n\nPlease put your guess here (one letter only, press 'enter' to enter your guess): ")
        guessing(guess)
    elif count2 == length:
      guess = input("\n\nYou already guessed that. Please put your guess here (one letter only, press 'enter' to enter your guess): ")
      guessing(guess)


def playhangman():
  #make sure he can access the .txt thingy
  #also shorter words are actually harder for hangman.. should we add longer words?
  global word
  word = wordlist[random.randint(0,14)]
  global bodyparts
  bodyparts = 0
  drawbodyparts(0)
  global tries
  tries = 9
  global length
  length = len(word) + 1
  for i in range(length - 1):
    print("_ ", end="")
  global guessedletters
  guessedletters = []
  global guess
  guess = input("\n\nPlease put your guess here (one letter only, press 'enter' to enter your guess): ")
  guessing(guess)

playhangman()
