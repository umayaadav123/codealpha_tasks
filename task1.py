import random
choices=["success","demand","anime","hangman",
         "chicken","biriyani","suspicious","olivia"]
secret=random.choice(choices)
progress=["_"]*len(secret)
wrong=-1
stages = [
    """
       +---+
           |
           |
           |
          ===
    """,
    """
       +---+
       O   |
           |
           |
          ===
    """,
    """
       +---+
       O   |
       |   |
           |
          ===
    """,
    """
       +---+
       O   |
      /|   |
           |
          ===
    """,
    """
       +---+
       O   |
      /|\  |
           |
          ===
    """,
    """
       +---+
       O   |
      /|\  |
      /    |
          ===
    """,
    """
       +---+
       O   |
      /|\  |
      / \  |
          ===
    """
]
attempts=len(stages)
while(attempts>0):
    print("Word:"," ".join(progress))
    found=False
    user=input("Guess the letters of the word ").lower()
    for index,letter in enumerate(secret):
        if user==letter:
            progress[index]=user
            found=True
    if not found:
        print("not found try again")
        attempts-=1
        wrong+=1
        print(stages[wrong])
        
        print("U have only",attempts,"attempts")
        

    if"_" not in progress:
        print("Ohh u guessed the word correctly")
        break
if attempts==0:
        print("sorry u exceeded the attempts and the word was:",secret)

        


        