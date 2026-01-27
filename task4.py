def chatbot():
    print("chatboat:hi! type somthing(hello/how are you/bye)")
    while True:
        user=input("you:").lower()
        if user=="hello":
            print("chatbot:hi")
        elif user=="how are you":
            print("chatbot:i'm fine,thanks")
        elif user=="bye":
            print("chatbot:Good bye!")
            break
        else:
            print("chatbot:sorry i don't understand")
chatbot()