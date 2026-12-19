import pandas as pd
import numpy as np

np.random.seed(42)

def generate_stats(position):
    """Generate realistic performance stats based on player position"""

    if position == "Goalkeeper":
        goals = np.random.randint(0, 1)
        assists = np.random.randint(0, 2)
        pace = np.random.randint(40, 65)
        shooting = np.random.randint(10, 30)
        passing = np.random.randint(40, 70)
        dribbling = np.random.randint(20, 45)
        defending = np.random.randint(30, 55)
        physical = np.random.randint(60, 85)

    elif position == "Defence":
        goals = np.random.randint(0, 6)
        assists = np.random.randint(0, 5)
        pace = np.random.randint(55, 85)
        shooting = np.random.randint(20, 50)
        passing = np.random.randint(55, 80)
        dribbling = np.random.randint(40, 65)
        defending = np.random.randint(70, 95)
        physical = np.random.randint(70, 95)

    elif position == "Midfield":
        goals = np.random.randint(2, 15)
        assists = np.random.randint(2, 15)
        pace = np.random.randint(60, 88)
        shooting = np.random.randint(45, 75)
        passing = np.random.randint(70, 95)
        dribbling = np.random.randint(65, 90)
        defending = np.random.randint(40, 70)
        physical = np.random.randint(55, 80)

    else:  # Offence
        goals = np.random.randint(8, 30)
        assists = np.random.randint(3, 18)
        pace = np.random.randint(70, 96)
        shooting = np.random.randint(70, 95)
        passing = np.random.randint(55, 80)
        dribbling = np.random.randint(70, 92)
        defending = np.random.randint(15, 40)
        physical = np.random.randint(55, 85)

    return {
        "goals": goals,
        "assists": assists,
        "pace": pace,
        "shooting": shooting,
        "passing": passing,
        "dribbling": dribbling,
        "defending": defending,
        "physical": physical
    }

if __name__ == "__main__":
    df = pd.read_csv("data/players.csv")

    stats_list = df["position"].apply(generate_stats)
    stats_df = pd.DataFrame(stats_list.tolist())

    final_df = pd.concat([df, stats_df], axis=1)

    final_df.to_csv("data/players_with_stats.csv", index=False, encoding="utf-8-sig")
    print(f"Stats generated for {len(final_df)} players")
    print("File saved as data/players_with_stats.csv")