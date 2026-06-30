import random

words=['apple','banana','guava','strawberry','mango']
maxAttempts=6
attemptCounter=0 #incorrect attempts
guessedLetters=[]
placeHolder=['_']
won=False

def systemChoice(words):
    choice=random.choice(words)
    return choice.lower()

def DisplayHiddenWord(choice):
    outString=(len(choice)*placeHolder)
    return outString

def checkUserGuess(userGuess,outString,choice,attemptCounter):
    if userGuess in choice:
        for i in range(len(choice)):
            if choice[i]==userGuess:
                outString[i]=userGuess
    else:
        attemptCounter+=1
    return outString,attemptCounter



if __name__ == "__main__":
    print("Welcome to HANGMAN!!!!")
    print(f"Guess the word letter by letter, maximum failed attempts are {maxAttempts}.")

    choice=systemChoice(words)
    outString=(DisplayHiddenWord(choice))

    while attemptCounter<=maxAttempts:
        print(' '.join(outString))
        print(f"Guessed Letters: {guessedLetters}")
        print(f"Remaining Attempts: {maxAttempts-attemptCounter}")

        if maxAttempts-attemptCounter==0:
            break

        userGuess=input("Enter a letter: ").lower()

        #validation of userGuess
        while len(userGuess)>1 or len(userGuess)==0 or userGuess.isalpha()==False or userGuess in guessedLetters:
            if len(userGuess)>1 or len(userGuess)==0:
                print("The guessed letter should be 1 and should be an alphabet")
            elif userGuess.isalpha()==False:
                print("The guessed letter should be an alphabet")
            elif userGuess in guessedLetters:
                print("Letter already guessed!")
            userGuess=input("Enter a letter: ").lower()

        guessedLetters.append(userGuess)
        outString,attemptCounter=checkUserGuess(userGuess,outString,choice,attemptCounter)

        #check if game ends
        if ''.join(outString)==choice:
            print("You have correctly guessed the word!!!")
            print(choice)
            won=True
            break

    #game lost
    if not won:
        print("You lost the game! Better luck next time.")
        print(f"The word was {choice}")


    



    






