def ft_harvest_total():
    total = 0

    for day in (1, 2, 3):
        val = int(input(f"Day {day} harvest: "))
        total += val
    print(f"Total harvest: {total}")
