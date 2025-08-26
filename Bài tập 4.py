import random
your_money = 100
win_count = 0
lose_count = 0
print("Welcome to the Guessing Game!")
while True:
    if your_money <= 0:
        print("You've run out of money! Game over.")
        break
    your_money -= 5
    print(f"\n--- New Game ---")
    print(f"You have {your_money}$ left.")
    comp_number = random.randint(1, 100)
    level = int(input("Choose level [1,2,3]?\n# 1:easy, 2:medium, 3:hard "))
    times = 10 if level == 1 else 5 if level == 2 else 3
    is_win = False
    for time in range(times):
        your_num = int(input(f"Enter your guessing number #{time + 1}: "))
        if your_num == comp_number:
            is_win = True
            print("You are genius!!!")
            your_money += 10
            win_count += 1
            break
        elif your_num < comp_number:
            print("too low")
        else:
            print("too high")
    if not is_win:
        print("--------------------")
        print("Game over! You lose this round.")
        lose_count += 1
    print("--------------------")
    print(f"Current Report:")
    print(f"  - Wins: {win_count}")
    print(f"  - Losses: {lose_count}")
    print(f"  - Money left: {your_money}$")
    print("--------------------")
    cont = input("Dare to you to play again? [y/n]: ")
    if cont=="n" or cont=="N":
        print("--------------------")
        print("See you again")
        break