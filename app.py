import os

import pandas as pd
import requests
import streamlit as st

st.set_page_config(page_title="streamPick", page_icon="🎮", layout="wide")

CSV_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "steam_games.csv")


# ---------- Data ----------
def owners_mid(value):
    # "20000000 - 50000000" becomes 35000000
    low, high = str(value).split("-")
    return (float(low) + float(high)) / 2


@st.cache_data
def load_games():
    games = pd.read_csv(CSV_PATH)
    games["owners_mid"] = games["estimated_owners"].apply(owners_mid)
    return games


# ---------- Outside tool: Steam web API (public, no key needed) ----------
@st.cache_data(ttl=300, show_spinner=False)
def live_players(app_id):
    url = "https://api.steampowered.com/ISteamUserStats/GetNumberOfCurrentPlayers/v1/"
    try:
        response = requests.get(url, params={"appid": int(app_id)}, timeout=10)
        return response.json()["response"].get("player_count")
    except Exception:
        return None


# ---------- One function per sub-question ----------
def top_peak_players(games, n, with_live=False):
    # Sub-question 1: Crowds
    best = games.sort_values("peak_ccu", ascending=False).head(n)
    best = best[["appid", "name", "peak_ccu"]].copy()
    if with_live:
        best["live_now"] = best["appid"].apply(live_players)
    return best


def longest_playtime(popular, n):
    # Sub-question 2: Staying power
    best = popular.sort_values("avg_playtime_hours", ascending=False)
    return best[["name", "avg_playtime_hours"]].head(n)


def most_active_community(popular, n):
    # Sub-question 3 (my own idea): peak players per owner
    data = popular.copy()
    data["peak_per_owner"] = data["peak_ccu"] / data["owners_mid"]
    best = data.sort_values("peak_per_owner", ascending=False)
    return best[["name", "peak_per_owner"]].head(n)


def make_shortlist(popular, n):
    data = popular.copy()
    data["peak_per_owner"] = data["peak_ccu"] / data["owners_mid"]
    data["score"] = (
        data["peak_ccu"].rank(pct=True)
        + data["avg_playtime_hours"].rank(pct=True)
        + data["peak_per_owner"].rank(pct=True)
    )
    shortlist = data.sort_values("score", ascending=False).head(n).copy()
    shortlist["live_now"] = shortlist["appid"].apply(live_players)
    return shortlist


# ---------- Class ----------
class StreamPick:
    def __init__(self, name, peak, hours, community, live):
        self.name = name
        self.peak = peak
        self.hours = hours
        self.community = community
        self.live = live

    def has_audience_now(self):
        return self.live is not None and self.live >= 10000

    def card(self):
        if self.live is None:
            live_text = "unknown"
        else:
            live_text = f"{self.live:,}"
        return (f"**{self.name}**: peak {self.peak:,} players, {self.hours:.0f} hrs average playtime, "
                f"{self.community:.3f} peak players per owner, {live_text} playing now")


def build_picks(shortlist):
    picks = []
    for game in shortlist.to_dict("records"):
        live = game["live_now"]
        live = None if pd.isna(live) else int(live)
        picks.append(StreamPick(game["name"], int(game["peak_ccu"]), game["avg_playtime_hours"],
                                game["peak_per_owner"], live))
    return picks


# ---------- App ----------
st.title("🎮 streamPick: Steam game recommender")
st.write("Helps a Twitch or YouTube streamer decide which Steam game to play next by finding "
         "games with big crowds, long staying power, and an active community.")

games = load_games()

st.sidebar.header("Settings")
min_owners = st.sidebar.select_slider(
    "Only count games with at least this many owners",
    options=[10000, 50000, 100000, 500000, 1000000],
    value=100000,
)
n = st.sidebar.slider("How many games to show", 3, 10, 5)

popular = games[games["owners_mid"] >= min_owners].copy()
st.sidebar.write(f"{len(popular)} of {len(games)} games have at least {min_owners:,} owners.")

tab1, tab2, tab3, tab4 = st.tabs(
    ["1 · Crowds", "2 · Staying power", "3 · Active community", "Recommendation"]
)

with tab1:
    st.subheader("Which Steam games have the highest peak number of players online at the same time?")
    show_live = st.checkbox("Also show how many people are playing right now (Steam API)")
    crowds = top_peak_players(games, n, with_live=show_live)
    st.dataframe(crowds, hide_index=True)
    st.bar_chart(crowds.set_index("name")["peak_ccu"])

with tab2:
    st.subheader("Which games have the longest average playtime per owner?")
    staying = longest_playtime(popular, n)
    st.dataframe(staying, hide_index=True)
    st.bar_chart(staying.set_index("name")["avg_playtime_hours"])

with tab3:
    st.subheader("Which games have the most peak players relative to how many people own them?")
    community = most_active_community(popular, n)
    st.dataframe(community, hide_index=True)
    st.bar_chart(community.set_index("name")["peak_per_owner"])

with tab4:
    st.subheader("Which game should a streamer play next?")
    st.write("Each popular game is ranked from 0 to 1 on peak players, playtime, and community "
             "activity. The three ranks are added into a score, and the top games are checked "
             "for live players.")
    if st.button("Get my recommendation", type="primary"):
        with st.spinner("Checking live player counts..."):
            shortlist = make_shortlist(popular, n)
            picks = build_picks(shortlist)
        st.success(f"Stream **{picks[0].name}** next. It scores best across crowds, staying power, "
                   f"and community.")
        st.markdown("**The shortlist:**")
        for pick in picks:
            st.markdown("- " + pick.card())
        live_ok = [p.name for p in picks if p.has_audience_now()]
        if live_ok:
            st.markdown("**Best to stream right now (10,000+ players online):** " + ", ".join(live_ok))
        else:
            st.info("Live player counts were not available, so pick from the shortlist above.")
