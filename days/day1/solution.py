def day1():
    puzzle_dict = {}

    with open("input.txt", "r") as file:
        puzzle_input = [int(line.strip()) for line in file if line.strip()]

    for container_id in puzzle_input:
        puzzle_dict[container_id] = 0
        for most_common in puzzle_input:
            if most_common == container_id:
                puzzle_dict[container_id] += 1

    sorted_ids = sorted(puzzle_dict.items(), key=lambda x: x[1])

    return (
        f"Most common: {sorted_ids[-3:][::-1]}\n"
        f"Least common: {sorted_ids[:3]}"
    )


print(day1())