from random import randint

t= ["r","p","s"]
computer = t[randint(0,2)]
player = False
name = input("Enter Your Name:")
print("Type 'reset' to reset the score")

You = 0
PC = 0

def win():
    global You
    You += 1
    print (message)
    print('computer =', PC, '\n', name, '=', You)

def lose():
    global PC 
    PC+=1
    print (message)
    print('computer =', PC, '\n', name, '=', You)

    while player == False:
     player = input("Rock, Paper, Scissors?(r,p,s)")
    if player == computer:
        print("Tie!")
        print('Computer =', PC)
        print(name, '=', You)

    if player == "r":
        if computer == "p":
            message = "You lose! Paper covers Rock"
            lose()
        else:
            message = "You win! Rock crushes Scissors"
            win()
    if player == "p":
        if computer == "s":
            message = "You lose! Scissors cuts Paper"
            lose()
        else:
            message = "You win! Paper covers Rock"
            win()
    if player == "s":
        if computer == "r":
            message = "You lose! Rock crushes Scissors"
            lose()
        else:
            message = "You win! Scissors cuts Paper"
            win()

            if player == "reset":
                You = 1*0
                PC = 1*0
                print("The score has been reset!")
            else:
                print("That's not a valid play, Please select a valid option!")
                player = False
                computer = t[randint(0,2)]
                
    print(message)
    print('computer =', PC, '\n', name, '=', You)

