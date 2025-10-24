
player_position = 3
score = 0
speed = 1.0
streak = 0
game_running = True

while True:

    rock_position = random.randint(1, 5)
    print(f"Rock is falling in lane {rock_position}")
    print(f"Current lane: {player_lane}, Score: {score}")

    move = input("Move (L/R/Q): ").strip().upper()

    if move ==  "Q":
        print("You quit the game!")
        break
    if move == "L" and player_position > 1:
        player_position -= 1
    elif move == "R" and player_position < 5:
        player_position += 1
    else:
        print("You stayed in the same lane.")
        print("Your new lane is:", player_position)
        if player_position == rock_position:
            print("hit")
            print("break")
        else:
            print("you dodged the rock!")
            score += 1
            streak += 1
            if score % 5 == 0:
                if speed > 0.2:
                    speed -= 0.1
                    print("⚡ The rocks are falling faster!")
                    if streak == 3:
                        print("🔥 DODGE STREAK! +2 points")
                        points += 2
                        streak = 0
                        print(f"Game Over! Your final score was {score}")
                        print("Thanks for playing DODGE THE ROCKS!")