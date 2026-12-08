import math
def calculate_tent_cost(participants, tent_capacity, tent_price):
    num_tents = math.ceil(participants / tent_capacity)
    total = num_tents * tent_price
    return total

total1 = calculate_tent_cost(12, 4,100)
print(total1)

total2  = calculate_tent_cost(13, 4,100)
print(total2)