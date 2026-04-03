import sys


def main() -> None:
    """コマンドライン引数を処理するデモ関数"""
    print("=== Command Quest ===")
    args = sys.argv[1:]
    args_count = len(args)
    total_count = len(sys.argv)

    if args_count == 0:
        print("No arguments provided!")
        print(f"Program name: {sys.argv[0]}")
    else:
        print(f"Program name: {sys.argv[0]}")
        print(f"Arguments received: {args_count}")
        i = 1
        for arg in args:
            print(f"Argument {i}: {arg}")
            i += 1
    print(f"Total arguments: {total_count}")


if __name__ == "__main__":
    main()
