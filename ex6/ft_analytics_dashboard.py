def main() -> None:
    """List, Dict, Set内包表記のデモ関数"""
    game_data = [
        {
            "name": "alice",
            "score": 2300,
            "active": True,
            "region": "north",
            "achievement": [
                "first_kill",
                "level_10",
                "boss_slayer",
                "first_kill",
                "level_10"
            ]
        },
        {
            "name": "bob",
            "score": 1800,
            "active": True,
            "region": "east",
            "achievement": [
                "first_kill",
                "level_10",
                "boss_slayer"
            ]
        },
        {
            "name": "charlie",
            "score": 2150,
            "active": True,
            "region": "central",
            "achievement": [
                "first_kill",
                "level_10",
                "boss_slayer",
                "first_kill",
                "level_10",
                "boss_slayer",
                "boss_slayer"
            ]
        },
        {
            "name": "diana",
            "score": 2050,
            "active": False,
            "region": "west",
            "achievement": [
                "first_kill",
                "first_kill",
                "level_10"
            ]
        }
    ]
    print("=== Game Analytics Dashboard ===")

    print("\n=== List comprehension Examples ===")
    high_score_player = [p["name"] for p in game_data if 2000 < p["score"]]
    doubled_score = [s["score"] * 2 for s in game_data]
    active_player = [a["name"] for a in game_data if a["active"]]

    print(f"High scores (>2000): {sorted(high_score_player)}")
    print(f"Scores doubled: {doubled_score}")
    print(f"Active players: {sorted(active_player)}")

    print("\n=== Dict comprehension Examples ===")
    player_score = {p["name"]: p["score"] for p in game_data if p["active"]}

    score_categories = {
        cat: len([s for s in game_data if func(s["score"])])
        for cat, func in {
           'high': lambda x: 2000 < x,
           'medium': lambda x: 1800 <= x <= 2100,
           'low': lambda x: x <= 1800
        }.items()
    }
    # dict内list内包表記
    # score_categories = {
    #         "high": len([s for s in game_data if 2000 <= s["score"]]),
    #         "medium": len([
    #             s for s in game_data
    #             if 1800 <= s["score"] and s["score"] <= 2100
    #         ]),
    #         "low": len([s for s in game_data if s["score"] <= 1800])
    # }
    achieve_count = {
            p["name"]: len(p["achievement"])
            for p in game_data
            if p["active"]
    }

    print(f"Player scores: {player_score}")
    print(f"Score categories: {score_categories}")
    print(f"Achievement counts: {achieve_count}")

    print("\n=== Set comprehension Examples ===")
    unique_player = {p["name"] for p in game_data}
    unique_achieve = {a for p in game_data for a in p["achievement"]}
    active_region = {reg["region"] for reg in game_data if reg["active"]}

    print(f"Unique players: {sorted(unique_player)}")
    print(f"Unique achievements: {unique_achieve}")
    print(f"Active regions: {active_region}")

    print("\n=== Combined Analysis ===")
    total_players = len(game_data)
    total_uni_achieve = len(unique_achieve)
    ave_score = sum([s["score"] for s in game_data]) / total_players
    top_player = max(game_data, key=lambda k: k["score"])

    print(f"Total players: {total_players}")
    print(f"Total unique_achievements: {total_uni_achieve}")
    print(f"Average score: {ave_score:.1f}")
    print(f"Top performer: {top_player['name']} ({top_player['score']} points,"
          f"{len(top_player['achievement'])} achievements)")


if __name__ == "__main__":
    main()
