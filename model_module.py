import pandas as pd
from sklearn.ensemble import RandomForestClassifier

df = pd.DataFrame({
    'home_score': [5, 3, 6, 7],
    'away_score': [3, 4, 2, 5],
    'run_diff': [2, -1, 4, 2],
    'home_win': [1, 0, 1, 1]
})

X_train = df[['home_score', 'away_score', 'run_diff']]
y_train = df['home_win']

model = RandomForestClassifier()
model.fit(X_train, y_train)
