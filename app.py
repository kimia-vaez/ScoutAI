import streamlit as st
import pandas as pd
import plotly.graph_objects as go
from datetime import date
from scout_engine import load_players, build_similarity_matrix, find_similar_players

# Page configuration
st.set_page_config(
    page_title="ScoutAI - Find the Next Star",
    page_icon="⚽",
    layout="wide"
)

# Custom CSS styling
st.markdown("""
<style>
    .stApp {
        
    background:
        radial-gradient(circle at 15% 20%, rgba(0,212,255,0.10) 0%, transparent 40%),
        radial-gradient(circle at 85% 80%, rgba(0,153,204,0.12) 0%, transparent 45%),
        radial-gradient(circle at 50% 100%, rgba(0,212,255,0.06) 0%, transparent 50%),
        linear-gradient(160deg, #0A0D12 0%, #0E1117 40%, #131722 70%, #0E1117 100%);
    background-attachment: fixed;
}
    h1 {
        color: #00D4FF;
        font-weight: 800;
    }
    div[data-testid="stMetricValue"] {
        color: #00D4FF;
    }
    .stButton > button {
        background: linear-gradient(90deg, #00D4FF, #0099CC);
        color: #0E1117;
        font-weight: 700;
        border: none;
        border-radius: 8px;
    }
    .stButton > button:hover {
        background: linear-gradient(90deg, #0099CC, #00D4FF);
        color: white;
    }
    div[data-testid="stDataFrame"] {
        border: 1px solid #2A2F3E;
        border-radius: 10px;
    }
    .player-card {
        background: linear-gradient(135deg, #1A1F2E, #131722);
        border: 1px solid #2A2F3E;
        border-radius: 12px;
        padding: 20px;
        text-align: center;
    }
</style>
""", unsafe_allow_html=True)

# Load data (cached so it doesn't reload every time)
@st.cache_data
def get_data():
    df = load_players()
    df["date_of_birth"] = pd.to_datetime(df["date_of_birth"])
    today = pd.Timestamp(date.today())
    df["age"] = ((today - df["date_of_birth"]).dt.days // 365)
    similarity_matrix = build_similarity_matrix(df)
    return df, similarity_matrix

df, similarity_matrix = get_data()

STAT_COLS = ["pace", "shooting", "passing", "dribbling", "defending", "physical"]

def radar_chart(player_row):
    """Build a radar chart for one player's stats"""
    values = [player_row[c] for c in STAT_COLS]
    values += values[:1]  # close the loop
    labels = STAT_COLS + [STAT_COLS[0]]

    fig = go.Figure()
    fig.add_trace(go.Scatterpolar(
        r=values,
        theta=labels,
        fill='toself',
        line_color='#00D4FF',
        fillcolor='rgba(0, 212, 255, 0.3)'
    ))
    fig.update_layout(
        polar=dict(
            bgcolor='#131722',
            radialaxis=dict(visible=True, range=[0, 100], color='#888'),
            angularaxis=dict(color='#FAFAFA')
        ),
        paper_bgcolor='rgba(0,0,0,0)',
        font_color='#FAFAFA',
        showlegend=False,
        height=350,
        margin=dict(l=40, r=40, t=40, b=40)
    )
    return fig

# Header
st.title("⚽ ScoutAI")
st.caption("Find the next star player using AI-powered similarity matching")
st.info("Demo mode uses fictional players. All performance statistics are simulated.")
# ============================================================
# SIDEBAR - ALL FILTERS TOGETHER
# ============================================================
st.sidebar.header("🔎 Filters")

positions = df["position"].unique().tolist()
selected_positions = st.sidebar.multiselect("Position", positions, default=positions)

nationalities = sorted(df["nationality"].dropna().unique().tolist())
selected_nationalities = st.sidebar.multiselect("Nationality", nationalities)

min_age, max_age = int(df["age"].min()), int(df["age"].max())
age_range = st.sidebar.slider("Age range", min_age, max_age, (min_age, max_age))

leagues = df["league"].unique().tolist()
selected_leagues = st.sidebar.multiselect("League", leagues, default=leagues)

st.sidebar.divider()
st.sidebar.subheader("📊 Minimum Stats")

min_pace = st.sidebar.slider("Pace", 0, 100, 0)
min_shooting = st.sidebar.slider("Shooting", 0, 100, 0)
min_passing = st.sidebar.slider("Passing", 0, 100, 0)
min_dribbling = st.sidebar.slider("Dribbling", 0, 100, 0)
min_defending = st.sidebar.slider("Defending", 0, 100, 0)
min_physical = st.sidebar.slider("Physical", 0, 100, 0)

# ============================================================
# APPLY ALL FILTERS
# ============================================================
filtered_df = df[
    (df["position"].isin(selected_positions)) &
    (df["age"] >= age_range[0]) &
    (df["age"] <= age_range[1]) &
    (df["league"].isin(selected_leagues)) &
    (df["pace"] >= min_pace) &
    (df["shooting"] >= min_shooting) &
    (df["passing"] >= min_passing) &
    (df["dribbling"] >= min_dribbling) &
    (df["defending"] >= min_defending) &
    (df["physical"] >= min_physical)
]

if selected_nationalities:
    filtered_df = filtered_df[filtered_df["nationality"].isin(selected_nationalities)]

# Overall score = average of all stats (used for ranking Top 3)
filtered_df = filtered_df.copy()
filtered_df["overall_score"] = filtered_df[STAT_COLS].mean(axis=1).round(1)
filtered_df = filtered_df.sort_values("overall_score", ascending=False)

# ============================================================
# KPI METRIC CARDS
# ============================================================
st.subheader(f"🎯 Search Results — {len(filtered_df)} players match")

if len(filtered_df) > 0:
    kpi1, kpi2, kpi3, kpi4 = st.columns(4)
    kpi1.metric("Players Found", len(filtered_df))
    kpi2.metric("Avg Age", round(filtered_df["age"].mean(), 1))
    kpi3.metric("Avg Overall Score", round(filtered_df["overall_score"].mean(), 1))
    kpi4.metric("Top Score", filtered_df["overall_score"].max())

    # ============================================================
    # TOP 3 PLAYER CARDS
    # ============================================================
    st.write("")
    top3 = filtered_df.head(3)
    card_cols = st.columns(len(top3))

    for i, (col, (_, player)) in enumerate(zip(card_cols, top3.iterrows())):
        with col:
            st.markdown(f"""
            <div class="player-card" style="height: 230px; display: flex; flex-direction: column; justify-content: center; overflow: hidden;">
                <h3 style="color:#00D4FF; margin-bottom:5px; font-size: 18px; line-height: 1.3; overflow: hidden; text-overflow: ellipsis; display: -webkit-box; -webkit-line-clamp: 2; -webkit-box-orient: vertical;">#{i+1} {player['name']}</h3>
                <p style="color:#888; margin:0;">{player['position']} | {player['team']}</p>
                <h1 style="color:#00D4FF; margin:10px 0;">{player['overall_score']}</h1>
                <p style="color:#888; margin:0;">Overall Score</p>
            </div>
            """, unsafe_allow_html=True)
    st.write("")
    st.dataframe(
        filtered_df[["name", "position", "nationality", "age", "team", "league",
                     "pace", "shooting", "passing", "dribbling", "defending", "physical", "overall_score"]],
        use_container_width=True,
        height=350
    )
    csv_data = filtered_df.to_csv(index=False).encode("utf-8-sig")
    st.download_button(
        label="📥 Download Results as CSV",
        data=csv_data,
        file_name="scoutai_results.csv",
        mime="text/csv"
    )
else:
    st.warning("No players match your filters. Try adjusting them.")

# ============================================================
# PLAYER RADAR CHART + SIMILAR PLAYERS
# ============================================================
st.divider()
st.subheader("🔍 Player Analysis")

col1, col2 = st.columns([3, 1])
with col1:
    player_list = filtered_df["name"].tolist() if len(filtered_df) > 0 else df["name"].tolist()
    selected_player = st.selectbox("Choose a player", player_list)
with col2:
    st.write("")
    st.write("")
    search_clicked = st.button("Find Similar Players", use_container_width=True)

player_row = df[df["name"] == selected_player].iloc[0]

chart_col, info_col = st.columns([2, 1])
with chart_col:
    st.plotly_chart(radar_chart(player_row), use_container_width=True)
with info_col:
    st.write("")
    st.metric("Position", player_row["position"])
    st.metric("Age", int(player_row["age"]))
    st.metric("Team", player_row["team"])
    st.metric("Nationality", player_row["nationality"])

if search_clicked:
    similar_players = find_similar_players(selected_player, df, similarity_matrix, top_n=5)
    if similar_players is not None:
        st.success(f"Players similar to **{selected_player}**:")
        st.dataframe(similar_players, use_container_width=True)
    else:
        st.warning("No similar players found.")

# ============================================================
# FULL PLAYER DATABASE (BOTTOM)
# ============================================================
st.divider()
st.subheader(f"📋 Full Player Database — {len(df)} players")
st.dataframe(df, use_container_width=True, height=350)
# ============================================================
# COMPARE TWO PLAYERS
# ============================================================
st.divider()
st.subheader("⚖️ Compare Two Players")

comp_col1, comp_col2 = st.columns(2)
with comp_col1:
    player_a_name = st.selectbox("Player A", df["name"].tolist(), key="player_a")
with comp_col2:
    player_b_name = st.selectbox("Player B", df["name"].tolist(), key="player_b", index=1)

player_a = df[df["name"] == player_a_name].iloc[0]
player_b = df[df["name"] == player_b_name].iloc[0]

fig_compare = go.Figure()

values_a = [player_a[c] for c in STAT_COLS]
values_a += values_a[:1]
values_b = [player_b[c] for c in STAT_COLS]
values_b += values_b[:1]
labels = STAT_COLS + [STAT_COLS[0]]

fig_compare.add_trace(go.Scatterpolar(
    r=values_a, theta=labels, fill='toself',
    name=player_a_name, line_color='#00D4FF',
    fillcolor='rgba(0, 212, 255, 0.25)'
))
fig_compare.add_trace(go.Scatterpolar(
    r=values_b, theta=labels, fill='toself',
    name=player_b_name, line_color='#FF6B6B',
    fillcolor='rgba(255, 107, 107, 0.25)'
))

fig_compare.update_layout(
    polar=dict(
        bgcolor='#131722',
        radialaxis=dict(visible=True, range=[0, 100], color='#888'),
        angularaxis=dict(color='#FAFAFA')
    ),
    paper_bgcolor='rgba(0,0,0,0)',
    font_color='#FAFAFA',
    showlegend=True,
    legend=dict(orientation="h", yanchor="bottom", y=1.05),
    height=450
)

st.plotly_chart(fig_compare, use_container_width=True)

comp_info1, comp_info2 = st.columns(2)
with comp_info1:
    st.markdown(f"**{player_a_name}**")
    st.caption(f"{player_a['position']} | {player_a['team']} | {player_a['nationality']}")
with comp_info2:
    st.markdown(f"**{player_b_name}**")
    st.caption(f"{player_b['position']} | {player_b['team']} | {player_b['nationality']}")