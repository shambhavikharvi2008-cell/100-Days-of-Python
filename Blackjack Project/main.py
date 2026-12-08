from art import logo
import random
cards = [11, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10]
i=0

def want_cards():
    want_another_card=input("Type 'y' to get another card ,type 'n' to pass: ").lower()
    if want_another_card=='y':
        your_card.append(random.choice(cards))
        print(f"\t Your card: {your_card}, current score : {sum(your_card)}")
        print(f"\t Computers card: {computer_final_hand}, current score : {sum(computer_final_hand)}")
        check_game_status()
    else:
        while sum(computer_final_hand)<17:
            computer_final_hand.append(random.choice(cards))
        print(f"Your card: {your_card}, current score : {sum(your_card)}")
        print(f"Computers card: { computer_final_hand}, current score : {sum(computer_final_hand)}")
        if sum(computer_final_hand)>21:
            print(f"\tyour final hand: {your_card}, final_score:{sum(your_card)}")
            print(f"\tcomputer's final hand:{computer_final_hand}, final score: {sum(computer_final_hand)}")
            print("you win 😎")
        else:
            if sum(computer_final_hand)>sum(your_card):
                print(f"\tyour final hand: {your_card}, final_score:{sum(your_card)}")
                print(f"\tcomputer's final hand:{computer_final_hand}, final score: {sum(computer_final_hand)}")
                print("you lose 😭")
            elif sum(computer_final_hand)==sum(your_card):
                print(f"\tyour final hand: {your_card}, final_score:{sum(your_card)}")
                print(f"\tcomputer's final hand:{computer_final_hand}, final score: {sum(computer_final_hand)}")
                print("draw 🫨")
            else:
                print(f"\tyour final hand: {your_card}, final_score:{sum(your_card)}")
                print(f"\tcomputer's final hand:{computer_final_hand}, final score: {sum(computer_final_hand)}")
                print("you won 😎")


def check_game_status():

    if sum(your_card)==21:
        print(f"\tyour final hand: {your_card}, final_score:{sum(your_card)}")
        print(f"\tcomputer's final hand:{computer_final_hand}, final score: {sum(computer_final_hand)}")
        print("you won a blackjack 😎🔥")
    elif sum(computer_final_hand)==21:
        print(f"\tyour final hand: {your_card}, final_score:{sum(your_card)}")
        print(f"\tcomputer's final hand:{computer_final_hand}, final score: {sum(computer_final_hand)}")
        print("you lose 😭")
    else:
        if sum(your_card)>21:
            for i in range (len(your_card)):
                if your_card[i]==11:
                    your_card[i]=1

                    if sum(your_card)<=21:
                        break
            if sum(your_card)>21:
                print(f"\tyour final hand: {your_card}, final_score:{sum(your_card)}")
                print(f"\tcomputer's final hand:{computer_final_hand}, final score: {sum(computer_final_hand)}")
                print("You went over .You lose😭")
            else:
                want_cards()

        else:
            want_cards()

game_on=True
while game_on:
    want_to_play=input("Do you want to play game of Blackjack?Type 'y' or 'n' : ").lower()
    if want_to_play=='y':

        your_card = []
        computers_first_card =random.choice(cards)
        computer_final_hand=[computers_first_card]

        print(logo)
        for i in range(2):
            your_card.append(random.choice(cards))

        print(f"\t Your cards:{your_card} , current score: {sum(your_card)}")
        print(f"\t Computer's first card: {computers_first_card}")
        check_game_status()
    else:
        game_on=False





