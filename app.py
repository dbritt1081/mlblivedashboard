from flask import Flask, render_template_string
from model_module import model, X_train
from mlb_odds_module import fetch_daily_mlb_odds, predict_and_calculate

app = Flask(__name__)

@app.route('/')
def dashboard():
    games = fetch_daily_mlb_odds()
    games = predict_and_calculate(games, model)
    return render_template_string("""
    <!DOCTYPE html>
    <html>
    <head>
        <title>MLB Live Predictions</title>
        <meta name="viewport" content="width=device-width, initial-scale=1">
        <style>
            body { font-family: Arial, sans-serif; padding: 20px; background: #f4f4f4; }
            table { width: 100%; border-collapse: collapse; background: #fff; }
            th, td { padding: 12px; border: 1px solid #ddd; text-align: center; }
            th { background-color: #333; color: white; }
            h2 { text-align: center; }
        </style>
    </head>
    <body>
        <h2>Live MLB Win Predictions</h2>
        <table>
            <tr><th>Match</th><th>Model %</th><th>Implied %</th><th>Edge</th></tr>
            {% for g in games %}
            <tr>
                <td>{{ g.away }} @ {{ g.home }}</td>
                <td>{{ (g.model * 100) | round(1) }}%</td>
                <td>{{ (g.implied * 100) | round(1) }}%</td>
                <td>{{ (g.edge * 100) | round(1) }}%</td>
            </tr>
            {% endfor %}
        </table>
    </body>
    </html>
    """, games=games)
