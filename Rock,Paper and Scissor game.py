#Rock,Paper and Scissor game 
import random
choices=["r","p","s"]
emojis={"r":"🪨","p":"📄","s":"✂️"}
while True:
    user_choice=input("Rock,Paper or Scissor(r/p/s):")
    if user_choice not in choices:
        print("Invalid choice:")
        continue
    else:
        computer_choice=random.choice(choices)
        print(f"You chose {emojis[user_choice]}")
        print(f"Computer chose {emojis[computer_choice]}") 
        if ((user_choice == "r" and computer_choice == "s") or \
        (user_choice == "s" and computer_choice == "p") or \
        (user_choice == "p" and computer_choice == "r")):
            print("You Win!")
        elif user_choice==computer_choice:
            print("Tie!")
        else:
            print("Computer Win!")
        play=input("Continue(y/n):")
        if play.lower()=="n":
            break
        

