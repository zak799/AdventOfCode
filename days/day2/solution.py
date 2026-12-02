def day2():#inputs):
    """
    Day 2 solution.
    
    Algorithm: (target color - current color) mod total
    """
    steps_dict = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}

    with open("input.txt", "r") as file:
        for line in file:
            inputs = line.strip()

    curren_pos, total = 0, 0
    rearranged_total = 0
    
    for step in inputs:
        if step in steps_dict:
            total += (steps_dict[step] - curren_pos) % 6 or 6
            curren_pos = steps_dict[step]
    return total


#inputs = input("Steps: ")
#print(day2(inputs))

print(day2())