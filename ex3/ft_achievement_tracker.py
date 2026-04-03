def main() -> None:
    """union, intersection, differenceのデモ関数"""
    print("=== Achievement tracker System\n")

    alice_log = [
        "first_kill",
        "level_10",
        "first_kill",
        "treasure_hunter",
        "level_10",
        "speed_demon"
        ]
    bob_log = [
        "first_kill",
        "level_10",
        "boss_slayer",
        "collector",
        "level_10"
        ]
    charlie_log = [
        "level_10",
        "treasure_hunter",
        "boss_slayer",
        "speed_demon",
        "perfectionist",
        "boss_slayer"
        ]
    alice_achieve = set(alice_log)
    bob_achieve = set(bob_log)
    charlie_achieve = set(charlie_log)

    print(f"Player alice achievements: {alice_achieve}")
    print(f"Player bob achievements: {bob_achieve}")
    print(f"Player charlie achievements: {charlie_achieve}")

    all_achieve = alice_achieve.union(bob_achieve, charlie_achieve)
    print("\n=== Achievement Analytics ===")
    print(f"All unique achievements: {all_achieve}")
    print(f"Total unique achievements: {len(all_achieve)}")

    all_common = alice_achieve.intersection(bob_achieve, charlie_achieve)
    print(f"\nCommon to all plyers: {all_common}")

    a_rare = alice_achieve.difference(bob_achieve, charlie_achieve)
    b_rare = bob_achieve.difference(alice_achieve, charlie_achieve)
    c_rare = charlie_achieve.difference(bob_achieve, alice_achieve)
    all_rare = a_rare.union(b_rare, c_rare)
    print(f"Rare achievements(1 plyer): {all_rare}")

    a_b_common = alice_achieve.intersection(bob_achieve)
    a_unique = alice_achieve.difference(bob_achieve)
    b_unique = bob_achieve.difference(alice_achieve)
    print(f"\nAlice vs Bob common: {a_b_common}")
    print(f"Alice unique: {a_unique}")
    print(f"Bob unique: {b_unique}")


if __name__ == "__main__":
    main()
