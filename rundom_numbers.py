
import random
from random import uniform, randrange, choices

# # Generate a random floating-point number:
# print( random.random())
#
# # Select a random element from a list:
#
# my_colors = ['red', 'green', 'blue', 'yellow', 'magenta', 'cyan']
#
# print(random.choice(my_colors))

# Shuffle a list in place:
# deck = [1,2,3,4,5,6,7,8,9]
# random.shuffle(deck)
#
# print(deck)
#
# print(uniform(2.5,10))
# print(randrange(2,11, 2))
#
# print(choices(my_colors, k=3))
# print(choices(my_colors, k=2))

lower_bound = input("Enter lower bound: ")
upper_bound = input("Enter upper bound: ")

print(randrange(int(lower_bound), int(upper_bound)))