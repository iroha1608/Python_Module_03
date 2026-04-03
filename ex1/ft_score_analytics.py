import sys


def main() -> None:
    """コマンドライン引数でスコアを指定して、プレイヤーのスコア分析を行うデモ関数"""
    print("=== Player Score Analytics ===")
    if len(sys.argv) < 2:
        print("No Scores provided.", end=" ")
        print(f"Usage: python3 {sys.argv[0]} <score1> <score2> ...")
        return

    scores = []
    for arg in sys.argv[1:]:
        try:
            score = int(arg)
            scores.append(score)
        except ValueError:
            print("Error: Invalid score detected. All score must be integers.")
            return

    total_players = len(scores)
    if total_players == 0:
        return
    total_score = sum(scores)
    average_score = total_score / total_players
    high_score = max(scores)
    low_score = min(scores)
    score_range = high_score - low_score

    print(f"Scores processed: {scores}")
    print(f"Total players: {total_players}")
    print(f"Total score: {total_score}")
    print(f"Average score: {average_score:.1f}")
    print(f"High score: {high_score}")
    print(f"Low score: {low_score}")
    print(f"Score range: {score_range}")


if __name__ == "__main__":
    main()
