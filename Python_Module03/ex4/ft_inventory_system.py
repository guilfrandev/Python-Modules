import sys


def parser(args: list[str]) -> dict:
    args_iterable = list(args)[1:]
    items = {}
    for selected in args_iterable:
        splited = selected.split(":")
        if not splited[1:] or splited[2:]:
            print(f"Error - invalid parameter '{selected}'")
        else:
            if splited[0] in items:
                print(f"Redundant item '{splited[0]}' - discarding")
            else:
                try:
                    items.update({splited[0]: int(splited[1])})
                except ValueError as error:
                    print(f"Quantity error for '{splited[0]}': {error}")
    return items


if __name__ == "__main__":
    print("=== Inventory System Analysis ===")
    items = parser(sys.argv)
    print(f"Got inventory: {items}")
    keys = list(dict.keys(items))
    values = list(dict.values(items))
    total_keys = len(keys)
    total_values = sum(values)
    print(f"Item list: {keys}")
    print(f"Total quantity of the {total_keys} items: {total_values}")
    if total_values > 0:
        for i in keys:
            print(f"Item {i} represents "
                  f"{round(items[i]/total_values * 100, 1)}%")
    if total_keys > 0:
        most = keys[0]
        least = keys[0]
        for i in keys:
            if items[i] > items[most]:
                most = i
            if items[i] < items[least]:
                least = i
        print(f"Item most abundant: {most} with quantity {items[most]}")
        print(f"Item least abundant: {least} with quantity {items[least]}")
    new_item = {"magic_item": 1}
    items.update(new_item)
    print(f"Updated inventory: {items}")
