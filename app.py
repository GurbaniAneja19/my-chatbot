print("Namaste, Satshri Akal, khama ghani, Ram Ram, Adab! Wecome to Dost-e-bot")
print("You can ask me basic questions, type 'bye' to exit from the bot") 

# chatbot memory Creation[dictonary of responses]
it_ResponseAs={
    "hello":"hi,you are welcome. How do you come here today?",
    "how are you":"I am good,thankyou",
    "who are you":"I am a smart chatbot",
    "motivate me":"You are the finnest person in yourself, you are already doing great in your life, dont worry, keep going!",
}
#method/function to get response of chatbot
def getResponseOfBot(userQuestion):
    userQuestion=userQuestion.lower()
    for eachKey in it_ResponseAs:
        if eachKey in userQuestion:
            return it_ResponseAs[eachKey]
    return "I am not aware about it yet"
#take user input
while True:
    userSays= input("please ask your question:")
    reply=getResponseOfBot(userSays)
    print("Bot Response: ",reply)
    if "bye" in userSays.lower():
        break