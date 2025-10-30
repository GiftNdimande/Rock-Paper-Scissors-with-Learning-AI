#!/usr/bin/env python3
"""
rps_ai.py
Rock–Paper–Scissors with a learning AI.

The AI observes your past moves and predicts what you'll play next.
Then it plays the counter move.

Controls:
    Type "rock", "paper", or "scissors" to play.
    Type "q" or "quit" to exit.
"""

import random
from collections import Counter

MOVES = ["rock", "paper", "scissors"]

WIN_RULES = {
    "rock": "scissors",     # rock beats scissors
    "paper": "rock",        # paper beats rock
    "scissors": "paper"     # scissors beats paper
}

def get_ai_move(player_history):
    """
    Predicts player's next move based on their history.
    Strategy:
      - Find the player's most common previous move.
      - Play the counter to that.
    If not enough data, pick random.
    """
    if len(player_history) < 3:
        return random.choice(MOVES)
    freq = Counter(player_history)
    predicted = freq.most_common(1)[0][0]
    # Play what beats the predicted move
    for move, beats in WIN_RULES.items():
        if beats == predicted:
            return move
    return random.choice(MOVES)

def winner(player, ai):
    if player == ai:
        return "draw"
    elif WIN_RULES[player] == ai:
        return "player"
    else:
        return "ai"

def main():
    print("Rock–Paper–Scissors (AI Edition)")
    print("Type rock, paper, or scissors to play. Type 'q' to quit.\n")

    player_history = []
    stats = {"player": 0, "ai": 0, "draw": 0}

    while True:
        player_move = input("Your move: ").strip().lower()
        if player_move in ("q", "quit", "exit"):
            print("\n Thanks for playing!")
            break
        if player_move not in MOVES:
            print("Invalid move! Choose rock, paper, or scissors.")
            continue

        ai_move = get_ai_move(player_history)
        print(f"AI plays: {ai_move}")

        result = winner(player_move, ai_move)
        stats[result] += 1
        player_history.append(player_move)

        if result == "draw":
            print("It's a draw!")
        elif result == "player":
            print("You win this round!")
        else:
            print("AI wins this round!")

        print(f"Score: You {stats['player']} | AI {stats['ai']} | Draws {stats['draw']}")
        print("-" * 40)

    # End summary
    print("\nFinal results:")
    print(f"You: {stats['player']} | AI: {stats['ai']} |  Draws: {stats['draw']}")
    if stats["player"] > stats["ai"]:
        print("You beat the AI!")
    elif stats["player"] < stats["ai"]:
        print("The AI outsmarted you!")
    else:
        print("It’s a tie overall!")

if __name__ == "__main__":
    main()
