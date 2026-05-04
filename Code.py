import random

print("Rock Paper Scissors Lizard Spock")
print("1) ✊\n2) ✋\n3) ✌️\n4) 🦎\n5) 🖖")

while True: #So that the input corresponds with the choices
    try:
        User = int(input("Pick a number: "))
        if User in [1, 2, 3, 4, 5]:
            break
        else:
            print("Please choose 1, 2, 3, 4, or 5.")
    except:
        print("Invalid input. Enter a number.")
CPU = random.randint(1,5)

if User == 1:
    print("You chose: ✊")
elif User == 2:
    print("You chose: ✋")
elif User == 3:
    print("You chose: ✌️")
elif User == 4:
    print("You Chose: 🦎")
else:
    print("You Chose: 🖖")
    
if CPU == 1:
    print("CPU chose: ✊")
elif CPU == 2:
    print("CPU chose: ✋")
elif CPU == 3:
    print("CPU chose: ✌️")
elif CPU == 4:
    print("CPU Chose: 🦎")
else:
    print("CPU Chose: 🖖")

if User == CPU:
    print("It's a tie!")
elif (User == 1 and CPU == 3) or (User == 1 and CPU == 4) or \
     (User == 2 and CPU == 1) or (User == 2 and CPU == 5) or \
     (User == 3 and CPU == 2) or (User == 3 and CPU == 4) or \
     (User == 4 and CPU == 2) or (User == 4 and CPU == 5) or \
     (User == 5 and CPU == 1) or (User == 5 and CPU == 3):
    print("You win!")
else:    print("Computer wins!")
