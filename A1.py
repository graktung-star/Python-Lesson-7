score = int(input("What is your match win percentage? "))
if score >= 90:
    print("You are good enough to play in the tournament")
else:
    medical = input("Do u have a medical reason for being bellow 90% win rate? ").lower()
    if medical == "yes" and score <= 70:
        print("You are not good enough to play in the tournament")
    elif medical == "yes" and score > 70:
        print("You are good enough to play in the tournament")
    else:
        print("You are not good enough to play in the tournament.")
            