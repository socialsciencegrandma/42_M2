def ft_water_reminder():
    days_num = int(input("Days since last watering: "))
    if days_num > 2:
        print("Water the plants!")
    else:
        print("Plants are fine")
