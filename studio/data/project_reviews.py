"""Score every held-out review with the model the repo ships.
usage: project_reviews.py <clone of FAKE-REVIEW-DETECTION-SYSTEM> <source fingerprint>"""
import sys, os, json, warnings; warnings.filterwarnings('ignore')
import joblib, numpy as np, pandas as pd
from sklearn.model_selection import train_test_split
R = sys.argv[1].rstrip('/')+'/'
df = pd.read_csv(R+'dataset/amazon_reviews_2018.csv').rename(columns={'text_': 'review'}).dropna(subset=['review'])
y = df['label'].map({'OR': 1, 'CG': 0})                                    # 1 written by a person, 0 by a machine
_, X, _, y = train_test_split(df.review.astype(str), y, test_size=.2, random_state=42, stratify=y)
d = joblib.load(R+'backend/model/results/review_pipeline.pkl').decision_function(X); y = y.values
ok = (d > 0) == (y == 1); o = np.argsort(d)
json.dump({'source': sys.argv[2], 'corpus': len(df), 'tested': len(X), 'accuracy': round(float(ok.mean()), 4), 'missed': int((~ok).sum()),
           'score': [int(v) for v in np.round(d[o]*100)], 'person': ''.join(map(str, y[o]))},
          open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'reviews.json'), 'w'), separators=(',', ':'))
print(len(X), 'scored,', int((~ok).sum()), 'missed,', round(float(ok.mean())*100, 2), '% | score range', d.min().round(2), d.max().round(2), np.percentile(d, [1, 25, 50, 75, 99]).round(2))
