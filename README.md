streamPick_steam_game_recommender

My app helps a Twitch or YouTube streamer decide which Steam game to play next by comparing player
activity, average playtime, and positive user reviews.

> A course project for **MIST 4600: Computer Programming in Business** at the University of Georgia's Terry College of Business (Fall 2026).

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
Coming soon

## AI Use Disclosure
Coming soon

## Author
Suryateja Billakanti
