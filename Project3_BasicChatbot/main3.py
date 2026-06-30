global greetings, byes
greetings=['hello','hi','salam','good morning','hey'] 
byes=['bye','goodbye','exit','quit']


def generateResponse(userInput):
    if userInput in greetings:
        return "Hello!"
    elif userInput=="how are you?" or userInput=="how are you":
        return "I am fine!!!"
    elif userInput in byes:
        return "Goodbye!"
    elif userInput=="who are you?" or userInput=="who are you":
        return "I am an AI ChatBot!"
    else:
        return "As of now, I do not understand that."



def main():

    print("WElCOME TO THE AI CHATBOT!!\n")
    print("")

    #Handling user input

    while True:
        userInput=input("User: ").lower()
        outString=generateResponse(userInput)
        print(outString)
        if outString=='Goodbye!':
            break
        
if __name__=="__main__":
    main()

        


        

    