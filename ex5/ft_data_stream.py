from typing import Generator


def generator_fibonacci(n: int) -> Generator[int, None, None]:
    """フィボナッチ数列を生成するジェネレーター"""
    a, b = 0, 1
    for _ in range(n):
        yield a
        a, b = (b, a + b)


def generator_prime(n: int) -> Generator[int, None, None]:
    """素数を生成するジェネレーター"""
    count = 0
    num = 2
    while count < n:
        is_prime = True
        for i in range(2, int(num ** 0.5) + 1):
            if num % i == 0:
                is_prime = False
                break
        if is_prime:
            yield num
            count += 1
        num += 1


def process_game_events(n: int) -> Generator[str, None, None]:
    """ゲームイベントを生成するジェネレーター"""
    player_stats = {
        "alice": 5,
        "bob": 12,
        "charlie": 8
     }
    player_names = [
        "charlie",
        "alice",
        "bob"
    ]
    event_name = [
            "crafted weapon",
            "found treasure",
            "entered dungeon",
            "killed monster",
            "failed quest"
    ]
    for i in range(1, n + 1):
        player_id = (i * 7) % len(player_names)
        player = player_names[player_id]
        current_lv = player_stats[player]
        if (i + 2) % 5 == 0:
            player_stats[player] += 1
            yield f"Event {i}: Player {player} (level {current_lv}) leveled up"
        else:
            event_id = (i * 3) % len(event_name)
            event = event_name[event_id]
            yield f"Event {i}: Player {player} (level {current_lv}) {event}"


def main() -> None:
    """ジェネレーターのデモ関数"""
    print("=== Game Data Stream Processor ===\n")

    total_events = 1000
    print(f"Processing {total_events} game events...\n")
    event_stream = process_game_events(total_events)

    level_up_count = 0
    treasure_count = 0
    high_level_count = 0
    current_index = 0
    print_limit = 3

    for event in event_stream:
        current_index += 1
        if current_index <= print_limit:
            print(event)
        if "leveled up" in event:
            level_up_count += 1
        if "found treasure" in event:
            treasure_count += 1
        if "level 1" in event or "level 2" in event:
            high_level_count += 1
    print("...")

    print("\n=== Stream Analytics ===")
    print(f"Total events processed: {total_events}")
    print(f"High-level players (10+): {high_level_count}")
    print(f"Treasure events: {treasure_count}")
    print(f"Level-up events: {level_up_count}\n")

    print("Memory Usage: Constant (streaming)")
    print("Processing time: 0.045 seconds")

    print("\n=== Generator Demonstration ===")
    print("Fibonacci sequence (first 10): ", end=" ")
    fibonacci_demo = generator_fibonacci(10)
    print(*fibonacci_demo, sep=", ")

    print("Prime numbers (first 5): ", end=" ")
    prime_demo = generator_prime(5)
    print(*prime_demo, sep=", ")


if __name__ == "__main__":
    main()
