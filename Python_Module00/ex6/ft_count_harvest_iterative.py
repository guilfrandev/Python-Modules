def ft_count_harvest_iterative() -> None:
    days_input = int(input("Days until harvest: "))
    for days_print in range(1, days_input + 1):
        print(f"Day {days_print}")
    print("Harvest time!")
