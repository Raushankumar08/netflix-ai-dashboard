import streamlit as st
import pandas as pd
import plotly.express as px

from ai_insights import (
    generate_dataset_summary,
    generate_trend_insights,
    get_content_recommendations,
    chat_with_data
)

# --------------------------------------------------
# PAGE CONFIG
# --------------------------------------------------

st.set_page_config(
    page_title="Netflix AI Dashboard",
    layout="wide",
    page_icon="🎬"
)

# --------------------------------------------------
# 🔥 ULTRA PRO MAX CSS
# --------------------------------------------------

st.markdown("""
<style>

/* GLOBAL */
html, body, [class*="css"] {
    background-color: #0b0c10;
    color: white;
}

/* HERO HEADER */
.hero {
    background: linear-gradient(to right, #000000, #141414);
    padding: 30px;
    border-radius: 15px;
    margin-bottom: 20px;
    box-shadow: 0px 0px 40px rgba(229,9,20,0.3);
}

.hero h1 {
    color: #E50914;
    font-size: 42px;
}

/* KPI CARDS */
.metric-card {
    background: rgba(255,255,255,0.05);
    padding: 25px;
    border-radius: 20px;
    text-align: center;
    backdrop-filter: blur(15px);
    box-shadow: 0 0 25px rgba(229,9,20,0.4);
    transition: 0.3s;
}

.metric-card:hover {
    transform: scale(1.05);
}

/* BUTTONS */
.stButton>button {
    background: linear-gradient(90deg, #E50914, #ff2e2e);
    border: none;
    border-radius: 10px;
    color: white;
    padding: 10px 20px;
    font-weight: bold;
}

/* INPUT */
.stTextInput input {
    background-color: #1a1a1a !important;
    color: white !important;
}

/* SIDEBAR */
section[data-testid="stSidebar"] {
    background: #111;
}

/* CHAT BOX */
.chat-box {
    background: rgba(255,255,255,0.05);
    padding: 15px;
    border-radius: 10px;
    margin-top: 10px;
}

</style>
""", unsafe_allow_html=True)

# --------------------------------------------------
# LOAD DATA
# --------------------------------------------------

@st.cache_data
def load_data():
    return pd.read_csv("data/netflix_cleaned.csv")

df = load_data()

# --------------------------------------------------
# SIDEBAR
# --------------------------------------------------

st.sidebar.title("🎯 Filters")

type_filter = st.sidebar.selectbox(
    "Type", ["All"] + list(df["type"].dropna().unique())
)

country_filter = st.sidebar.selectbox(
    "Country", ["All"] + sorted(df["country"].dropna().unique())
)

genre_filter = st.sidebar.selectbox(
    "Genre", ["All"] + sorted(df["Primary_Genre"].dropna().unique())
)

filtered_df = df.copy()

if type_filter != "All":
    filtered_df = filtered_df[filtered_df["type"] == type_filter]

if country_filter != "All":
    filtered_df = filtered_df[filtered_df["country"] == country_filter]

if genre_filter != "All":
    filtered_df = filtered_df[filtered_df["Primary_Genre"] == genre_filter]

# --------------------------------------------------
# 🎬 HERO HEADER
# --------------------------------------------------

st.markdown(f"""
<div class="hero">
    <h1>🎬 Netflix AI Intelligence</h1>
    <p>Total Titles: {len(filtered_df)} | AI-Powered Insights Dashboard</p>
</div>
""", unsafe_allow_html=True)

# --------------------------------------------------
# KPI CARDS
# --------------------------------------------------

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown(f"""
    <div class="metric-card">
        <h3>Total Titles</h3>
        <h1>{len(filtered_df)}</h1>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown(f"""
    <div class="metric-card">
        <h3>Movies</h3>
        <h1>{len(filtered_df[filtered_df['type']=='Movie'])}</h1>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown(f"""
    <div class="metric-card">
        <h3>TV Shows</h3>
        <h1>{len(filtered_df[filtered_df['type']=='TV Show'])}</h1>
    </div>
    """, unsafe_allow_html=True)

# --------------------------------------------------
# TABS
# --------------------------------------------------

tab1, tab2, tab3, tab4 = st.tabs([
    "📊 Dashboard",
    "🤖 AI Insights",
    "🎯 Strategy",
    "💬 Chat"
])

# --------------------------------------------------
# 📊 DASHBOARD
# --------------------------------------------------

with tab1:

    col1, col2 = st.columns(2)

    fig1 = px.pie(
        filtered_df,
        names="type",
        color_discrete_sequence=["#E50914", "#333"]
    )

    fig1.update_layout(paper_bgcolor="#0b0c10", font_color="white")

    col1.plotly_chart(fig1, use_container_width=True)

    top_genres = filtered_df["Primary_Genre"].value_counts().head(10)

    fig2 = px.bar(
        x=top_genres.values,
        y=top_genres.index,
        orientation="h",
        color=top_genres.values,
        color_continuous_scale="reds"
    )

    fig2.update_layout(paper_bgcolor="#0b0c10", font_color="white")

    col2.plotly_chart(fig2, use_container_width=True)

    yearly = filtered_df.groupby("Year_Added").size()

    fig3 = px.line(x=yearly.index, y=yearly.values)

    fig3.update_layout(paper_bgcolor="#0b0c10", font_color="white")

    st.plotly_chart(fig3, use_container_width=True)

# --------------------------------------------------
# 🤖 AI INSIGHTS
# --------------------------------------------------

with tab2:

    if st.button("Generate Summary"):
        st.write(generate_dataset_summary(filtered_df))

    if st.button("Trend Insights"):
        st.write(generate_trend_insights(filtered_df))

# --------------------------------------------------
# 🎯 STRATEGY
# --------------------------------------------------

with tab3:

    genre = st.selectbox("Genre", df["Primary_Genre"].dropna().unique())
    country = st.selectbox("Country", df["country"].dropna().unique())
    ctype = st.selectbox("Type", df["type"].unique())

    if st.button("Generate Strategy"):
        st.write(get_content_recommendations(genre, country, ctype))

# --------------------------------------------------
# 💬 CHAT
# --------------------------------------------------

with tab4:

    question = st.text_input("Ask anything about Netflix data")

    if st.button("Ask AI"):
        response = chat_with_data(question, filtered_df)

        st.markdown(f"""
        <div class="chat-box">
            {response}
        </div>
        """, unsafe_allow_html=True)

# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.markdown("""
---
<center>🚀 Built by Raushan Kumar | Netflix AI Dashboard</center>
""", unsafe_allow_html=True)