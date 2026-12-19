import requests
import pandas as pd
import os
from dotenv import load_dotenv

# Load API Key from .env file
load_dotenv()
API_KEY = os.getenv("FOOTBALL_API_KEY")

headers = {"X-Auth-Token": API_KEY}

# League codes we want to collect data from
LEAGUES = {
    "PL": "Premier League",
    "PD": "La Liga",
    "BL1": "Bundesliga",
    "SA": "Serie A",
    "FL1": "Ligue 1"
}

def get_teams(league_code):
    """Get list of teams in a league"""
    url = f"https://api.football-data.org/v4/competitions/{league_code}/teams"
    response = requests.get(url, headers=headers)
    if response.status_code == 200:
        return response.json()["teams"]
    else:
        print(f"Error fetching {league_code}: {response.status_code}")
        return []

def get_all_players():
    """Collect players from all leagues"""
    all_players = []

    for code, name in LEAGUES.items():
        print(f"Fetching data for {name}...")
        teams = get_teams(code)

        for team in teams:
            team_name = team["name"]
            squad = team.get("squad", [])

            for player in squad:
                all_players.append({
                    "name": player.get("name"),
                    "position": player.get("position"),
                    "nationality": player.get("nationality"),
                    "date_of_birth": player.get("dateOfBirth"),
                    "team": team_name,
                    "league": name
                })

    return pd.DataFrame(all_players)

if __name__ == "__main__":
    df = get_all_players()
    print(f"\nTotal players collected: {len(df)}")
    df.to_csv("data/players.csv", index=False, encoding="utf-8-sig")
    print("players.csv saved successfully")