import pandas as pd
from sklearn.preprocessing import MinMaxScaler
from sklearn.metrics.pairwise import cosine_similarity
from pathlib import Path
# Columns used to measure similarity between players
STAT_COLUMNS = ["goals", "assists", "pace", "shooting", "passing", "dribbling", "defending", "physical"]

def load_players():
    """Load original data or fallback to demo data."""

    data_dir = Path(__file__).resolve().parent / "data"

    original_path = data_dir / "players_with_stats.csv"
    demo_path = data_dir / "demo_players.csv"

    if original_path.exists():
        df = pd.read_csv(original_path)
    else:
        df = pd.read_csv(demo_path)

    df = df.dropna(subset=["position", "name"])
    df = df.reset_index(drop=True)

    return df

def build_similarity_matrix(df):
    """Scale stats and compute similarity between all players"""
    scaler = MinMaxScaler()
    scaled_stats = scaler.fit_transform(df[STAT_COLUMNS])

    similarity_matrix = cosine_similarity(scaled_stats)
    return similarity_matrix

def find_similar_players(player_name, df, similarity_matrix, top_n=5, same_position_only=True):
    """Find the most similar players to a given player"""

    if player_name not in df["name"].values:
        print(f"Player '{player_name}' not found in dataset.")
        return None

    player_index = df[df["name"] == player_name].index[0]
    player_position = df.iloc[player_index]["position"]

    similarity_scores = list(enumerate(similarity_matrix[player_index]))

    # Keep only players with the same position, if requested
    if same_position_only:
        similarity_scores = [
            (index, score) for index, score in similarity_scores
            if df.iloc[index]["position"] == player_position
        ]

    similarity_scores = sorted(similarity_scores, key=lambda x: x[1], reverse=True)

    # Skip the first result (it's the player himself, similarity = 1.0)
    top_matches = similarity_scores[1:top_n + 1]

    results = []
    for index, score in top_matches:
        results.append({
            "name": df.iloc[index]["name"],
            "position": df.iloc[index]["position"],
            "team": df.iloc[index]["team"],
            "similarity": round(score * 100, 1)
        })

    return pd.DataFrame(results)

if __name__ == "__main__":
    df = load_players()
    similarity_matrix = build_similarity_matrix(df)

    # Test with a goalkeeper this time
    test_player = "Kepa Arrizabalaga"
    print(f"Finding players similar to: {test_player}\n")

    similar = find_similar_players(test_player, df, similarity_matrix, top_n=5)
    print(similar)