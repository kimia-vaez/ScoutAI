# ⚽ ScoutAI – Football Scouting & Player Analysis

ScoutAI is an interactive football scouting application developed with Python and Streamlit. It helps users discover, analyze and compare football players.

## 🚀 Live Demo

[Try ScoutAI Live](https://scoutai-kimia.streamlit.app)

The live demo uses 12 fictional players and simulated performance statistics.

## Features

- Database of approximately 2,600 players from Europe's top five leagues
- Player similarity search using Cosine Similarity
- Feature normalization using MinMaxScaler
- Filters for position, age, nationality and league
- Interactive radar charts
- Player comparison
- Top 3 player recommendations
- CSV export

## Technologies

- Python 3.10
- Streamlit
- Pandas
- NumPy
- Scikit-learn
- REST API

## Data Source

Player data was obtained from football-data.org.
Performance statistics are simulated for demonstration purposes.

## Installation

1. Install the required dependencies:

```bash
pip install -r requirements.txt
```

2. Create a `.env` file based on `.env.example`
   and add your API key from football-data.org.

3. Create a folder named `data` in the project directory.

4. Collect player data:

```bash
python scout.py
```

5. Generate simulated performance statistics:

```bash
python generate-stats.py
```

6. Launch the application:

```bash
streamlit run app.py
```
## Application Screenshots

### Dashboard
![Dashboard](screenshots/dashboard.png)

### Player Analysis
![Player Analysis](screenshots/player-analysis.png)

### Player Comparison
![Player Comparison](screenshots/player-comparison.png)

### Player Database
![Player Database](screenshots/player-database.png)
## Author

Kimia Vaez
Master's Student in Applied Computer Science
Hochschule Mainz, Germany
