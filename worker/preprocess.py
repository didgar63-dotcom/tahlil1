from worker.utils import normalize
from sqlalchemy import create_engine, text
import os
DB_URL = os.getenv('DATABASE_URL')
engine = create_engine(DB_URL, pool_pre_ping=True)
def run(limit=500):
    with engine.begin() as conn:
        rows = conn.execute(text('SELECT id, content FROM posts ORDER BY inserted_at DESC LIMIT :l'), {'l': limit}).mappings().all()
        for r in rows:
            norm = normalize(r['content'])
            conn.execute(text('UPDATE posts SET content=:c WHERE id=:i'), {'c': norm, 'i': r['id']})
if __name__ == '__main__':
    run(1000)
