import sys


def parse_inventory(arguments: list[str]) -> dict[str, int]:
    inventory: dict[str, int] = {}
    for argument in arguments:
        parts = argument.split(":")
        if len(parts) != 2 or not parts[0].strip():
            print(f"Error - invalid parameter '{argument}'")
            continue

        item, quantity = parts
        item = item.strip()
        if item in inventory:
            print(f"Redundant item '{item}' - discarding")
            continue

        try:
            inventory[item] = int(quantity)
        except ValueError as error:
            print(f"Quantity error for '{item}': {error}")

    return inventory


def main() -> None:
    print("=== Inventory System Analysis ===")
    inventory = parse_inventory(sys.argv[1:])
    items = list(inventory.keys())
    total = sum(inventory.values())

    print(f"Got inventory: {inventory}")
    print(f"Item list: {items}")
    print(f"Total quantity of the {len(items)} items: {total}")

    if items:
        most = least = items[0]
        for item in items:
            quantity = inventory[item]
            if total:
                percentage = round(quantity * 100 / total, 1)
                print(f"Item {item} represents {percentage}%")
            else:
                print(f"Item {item} percentage is undefined (total is zero)")

            if quantity > inventory[most]:
                most = item
            if quantity < inventory[least]:
                least = item

        print(f"Item most abundant: {most} with quantity {inventory[most]}")
        print(f"Item least abundant: {least} with quantity {inventory[least]}")
    else:
        print("Inventory is empty.")

    new_item = "magic_item"
    suffix = 2
    while new_item in inventory:
        new_item = f"magic_item_{suffix}"
        suffix += 1
    inventory.update({new_item: 1})
    print(f"Updated inventory: {inventory}")


if __name__ == "__main__":
    main()
