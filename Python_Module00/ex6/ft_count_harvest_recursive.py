def ft_count_harvest_recursive() -> None:
    days_input = int(input("Days until harvest: "))

    def counter(day: int) -> None:
        if day > days_input:
            return
        print(f"Day {day}")
        counter(day + 1)

    counter(1)
    print("Harvest time!")
