import sys


def valid_argv(arg: str, inventory: dict) -> None:
    """コマンドライン引数を検証し、正しい形式であればインベントリに追加する関数"""
    try:
        if ':' not in arg:
            raise ValueError("Missing colon.")
        parts: list = arg.split(':')
        if len(parts) != 2:
            raise ValueError("Invalid format.")
        name = parts[0].strip()
        if not name:
            raise ValueError("Missing name.")
        values = int.__new__(int, parts[1])
        if values < 0:
            raise ValueError("Value greater than or equal to zero.")
        inventory.update({name: values})
    except ValueError as e:
        raise e


def sort_list(inventory: dict[str, int]) -> list[tuple[str, int]]:
    """インベントリを値の降順でソートしてリストとして返す関数"""
    items_list = []
    for key, value in inventory.items():
        items_list.append((key, value))
    n = len(items_list)
    for i in range(n):
        for j in range(0, n - i - 1):
            if items_list[j][1] < items_list[j+1][1]:
                temp = items_list[j]
                items_list[j] = items_list[j+1]
                items_list[j+1] = temp
    return items_list


def main() -> None:
    """辞書型のインベントリシステムを分析するデモ関数"""
    print("=== Inventory System Analysis ===")

    inventory = {}
    for arg in sys.argv[1:]:
        try:
            valid_argv(arg, inventory)
        except ValueError as e:
            print(f"Error processing '{arg}': {e} Use 'name:values'")
            continue

    if not inventory:
        print("No inventory data provided.")
        return

    total_items = 0
    for value in inventory.values():
        total_items += value
    unique_items = len(inventory)
    print(f"Total items in inventory: {total_items}")
    print(f"Unique item types: {unique_items}")

    print("\n=== Current Inventory ===")
    items_list = sort_list(inventory)

    ma_item = ""
    ma_value = -1
    la_item = ""
    la_value = total_items + 1
    for name, value in items_list:
        percent = (value / total_items) * 100
        if value == 1:
            print(f"{name}: {value} unit ({percent:.1f}%)")
        else:
            print(f"{name}: {value} units ({percent:.1f}%)")
        if ma_value < value:
            ma_value = value
            ma_item = name
        if value < la_value:
            la_value = value
            la_item = name

    print("\n=== Inventory Statistics ===")
    if ma_value == 1:
        print(f"Most abundant: {ma_item} ({ma_value} unit)")
    else:
        print(f"Most abundant: {ma_item} ({ma_value} units)")
    if la_value == 1:
        print(f"Least abundant: {la_item} ({la_value} unit)")
    else:
        print(f"Least abundant: {la_item} ({la_value} units)")

    print("\n=== Item Categories ===")
    categories = {
            "Moderate": {},
            "Scarce": {}
        }
    restock_list: list = []

    for name, value in inventory.items():
        if 3 < value:
            categories["Moderate"][name] = value
        else:
            categories["Scarce"][name] = value
        if value == 1:
            restock_list.append(name)
    print(f"Moderate: {categories['Moderate']}")
    print(f"Scarce: {categories['Scarce']}")

    print("\n=== Managemant Suggestions ===")
    print(f"Restock needed: {restock_list}")

    print("\n=== Dictionary Properties Demo ===")
    print(f"Dictionary keys: {list(inventory.keys())}")
    print(f"Dictionary values: {list(inventory.values())}")

    search_item = "sword"
    in_inventory = inventory.get(search_item)
    if in_inventory:
        print(f"Sample lookup - '{search_item}' in inventory: True")
    else:
        print(f"Sample lookup - '{search_item}' in inventory: False")


if __name__ == "__main__":
    main()
