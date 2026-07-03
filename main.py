import random
from art import logo
from art import vs
from game_data import data

winning = True
score = 0
while winning:
    print(logo)
    print(f"your current score is {score}")
    game = random.choice(data)
    print(f"compare A :{game["name"]} ,a {game["description"]}, from {game["country"]}")
    print(vs)
    second = random.choice(data)
    while second == game :
        second = random.choice(data)
    print(f"compare B :{second["name"]} ,a {second["description"]}, from {second["country"]}")
    correct_answer= input("who has more followers ? A or B   ").upper()

    if game["follower_count"] > second["follower_count"]:
        winner = "A"
    else:
        winner = "B"

    if correct_answer == winner:
        score += 1

        print("\n"*100)

    else:
        winning = False
        print("\n" * 20)
        print(logo)

        print(f"sorry you lose with score {score}")
