streamPick_steam_game_recommender

My app helps a Twitch or YouTube streamer decide which Steam game to play next by comparing player
activity, average playtime, and active community

> A course project for **MIST 4600: Computer Programming in Business** at the University of Georgia's Terry College of Business (Fall 2026).
## Live app

Try it here:https://streampick--steam-game-recommender-zk7dke4fpllffq5z6bbwar.streamlit.app/
## Problem
Who your user is, what decision they have to make, and why it's hard without your app. (2-3 sentences)
The user is a yt streamer and they can choose which game to play by comparing stats. Without my app youtube gamers or twitch streamers would have to scroll through a bunch of games with no knowledge of whats trending.

## What it does
My app answers three questions:
1. **Sub-question 1**:Which Steam games have the highest peak number of players online at the same time?
2. **Sub-question 2:** Which games have the longest average playtime per owner?
3. **Sub-question 3:** Which games have the most peak players relative to how many people own them (the most active community)?(own)
   
## Data
The [Steam Games Dataset](https://www.kaggle.com/datasets/artermiloff/steam-games-dataset) on Kaggle, collected in March 2025. The dataset is shared under the MIT License by its creator, artermiloff. This repo uses `steam_games.csv`, a smaller file made for the course: the 1,000 games with the most reviews.

## Built with
- Python and pandas, in Google Colab
- - Steam web API (`GetNumberOfCurrentPlayers`) for live player counts, using the `requests` package

## How to run it

1. Click **Open in Colab** at the top of the notebook, or open `streamPick_steam_game_recommender.ipynb` from this repository in [Google Colab](https://colab.research.google.com/).
2. Put `steam_games.csv` (in this repository) in your Google Drive, in the same folder as the notebook. The first cell looks for it in My Drive and in folders up to 3 levels down.
3. No API key is needed. The notebook uses Steam's public web API for live player counts, so there are no Colab Secrets to add. You do need an internet connection.
4. Choose **Runtime → Run all**. Allow access to Google Drive when Colab asks. The last cell takes about 10 seconds because it checks live players for 5 games.

If the first cell prints "Can't find steam_games.csv," check that the file is in your Drive and run that cell again.

## Example output


**Sub-question 1:** Counter-Strike 2 has the highest peak, with 1,212,356 players online at once:

```
       appid                  name  peak_ccu  live_now
0        730      Counter-Strike 2   1212356   <paste>
181  2246340  Monster Hunter Wilds    703236   <paste>
1     578080   PUBG: BATTLEGROUNDS    616738   <paste>
2        570                Dota 2    555977   <paste>
911  2001120         Split Fiction    201694   <paste>
```

**Sub-question 2:** FINAL FANTASY XIV Online keeps players longest, at about 838 hours on average:

```
                         name  avg_playtime_hours
254  FINAL FANTASY XIV Online               837.6
2                      Dota 2               717.2
0            Counter-Strike 2               553.2
220           Killing Floor 2               546.2
7                        Rust               353.2
```

**Sub-question 3 (my own idea):** NBA 2K25 has the most active community, with 0.059 peak players per owner:

```
                       name  peak_per_owner
988                NBA 2K25        0.059031
359        EA SPORTS FC™ 25        0.044683
826    Farming Simulator 25        0.039776
286  ARK: Survival Ascended        0.018929
793               Anno 1800        0.018903
```

**The shortlist:** the 5 games that score best across all three sub-questions, each printed as a card with its live player count:

```
- Counter-Strike 2
- Rust
- Hearts of Iron IV
- DayZ
- ARK: Survival Ascended
```

**Recommendation for the streamer:** stream Counter-Strike 2 first, since it has the biggest crowd and long playtime. The "Best to stream right now" list in the notebook shows which shortlist games have at least 10,000 players online today. See the last cells of the notebook for the output from the latest run.

## AI Use Disclosure
-I used AI tools: Yes

-Tools: Claude

-What I asked: draft the sub questions cells and plan, and help with the streamlit app

-What I added, changed, or fixed in the AI's output: changed the text cells and erros

-What I designed and wrote entirely myself: The sub questions and the problem and recomendation for the user

-I understand every line of code I am submitting: Yes

## Author
Suryateja Billakanti
