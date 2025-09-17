import os
from sqlalchemy import create_engine, text
import pandas as pd
DB_URL = os.getenv('DATABASE_URL')
engine = create_engine(DB_URL, pool_pre_ping=True)
def compute_signals(window=200, pos_thr=0.15, neg_thr=-0.15):
    with engine.begin() as conn:
        rows = conn.execute(text('''
          SELECT s.created_at, s.score, p.title, p.content
          FROM sentiments s JOIN posts p ON p.id = s.post_id
          ORDER BY s.created_at DESC LIMIT :w
        '''), {'w': window}).mappings().all()
        if not rows:
            return
        df = pd.DataFrame(rows)
        mean = df['score'].rolling(50, min_periods=10).mean().iloc[-1]
        rec = 'hold'; strength = float(abs(mean))
        if mean >= pos_thr: rec = 'buy'
        elif mean <= neg_thr: rec = 'sell'
        reason = {'window': window, 'mean': float(mean), 'sample': df.head(5).to_dict(orient='records')}
        conn.execute(text('INSERT INTO signals(topic, recommendation, strength, reason) VALUES (:t,:r,:s,:j)'), {'t': 'global', 'r': rec, 's': strength, 'j': reason})
if __name__ == '__main__':
    compute_signals()
