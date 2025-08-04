import os
import requests

def american_to_prob(odds):
    return 100 / (odds + 100) if odds > 0 else -odds / (-odds + 100)

def fetch_daily_mlb_odds():
    url = "https://api.the-odds-api.com/v4/sports/baseball_mlb/odds"
    params = {
      "regions": "us",
      "markets": "h2h",
      "oddsFormat": "american",
      "apiKey": os.getenv("ODDS_API_KEY")
    }
    resp = requests.get(url, params=params)
    data = resp.json()
    games = []
    for event in data:
        home = event["home_team"]
        away = event["away_team"]
        for b in event.get("bookmakers", []):
            for m in b.get("markets", []):
                if m.get("key") == "h2h":
                    outcomes = m["outcomes"]
                    odds_home = next(o["price"] for o in outcomes if o["name"]==home)
                    implied = american_to_prob(odds_home)
                    games.append({
                        "away": away, "home": home,
                        "odds_home": odds_home,
                        "implied": implied
                    })
                    break
            if games and games[-1]["home"] == home:
                break
    return games

def predict_and_calculate(games, model):
    import pandas as pd
    rows = []
    for g in games:
        avg_home = 5.0
        avg_away = 4.5
        run_diff = avg_home - avg_away
        features = pd.DataFrame([[avg_home, avg_away, run_diff]], columns=["home_score", "away_score", "run_diff"])
        model_prob = model.predict_proba(features)[0][1]
        g["model"] = model_prob
        g["edge"] = model_prob - g["implied"]
        rows.append(g)
    return rows
