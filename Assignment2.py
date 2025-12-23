# Assignment2.py

import random

# Print your name
print("Djamaloudine OURO AGBANDJALA")

flip_number = 0
heads_in_a_row = 0
tails_in_a_row = 0

while heads_in_a_row < 4 and tails_in_a_row < 4:
    flip = random.randint(0, 1)  # 0 = tails, 1 = heads
    if flip == 1:
        outcome = "heads"
        heads_in_a_row += 1
        tails_in_a_row = 0
    else:
        outcome = "tails"
        tails_in_a_row += 1
        heads_in_a_row = 0

    print(
        f"flip number {flip_number:3} is {outcome}! (heads in a row = {heads_in_a_row} and tails in a row = {tails_in_a_row})")
    flip_number += 1

# Announce winner
if heads_in_a_row == 4:
    print("heads won!!!")
else:
    print("tails won!!!")
