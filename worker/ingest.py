import feedparser, time, os
from sqlalchemy import create_engine, text
DB_URL = os.getenv('DATABASE_URL')
engine = create_engine(DB_URL, pool_pre_ping=True)
RSS_SOURCES = [
  'https://www.bbc.com/persian/index.xml',
  'https://www.irna.ir/rss',
  'https://www.isna.ir/rss',
]
def ingest_rss(limit_per=50):
    with engine.begin() as conn:
        for url in RSS_SOURCES:
            d = feedparser.parse(url)
            for e in d.get('entries', [])[:limit_per]:
                conn.execute(text("""
                  INSERT INTO posts (source, url, author, title, content, published_at)
                  VALUES (:source, :url, :author, :title, :content, :published)
                  ON CONFLICT (source, url) DO NOTHING
                """), dict(
                    source='rss', url=e.get('link'), author=e.get('author'),
                    title=e.get('title'), content=e.get('summary',''),
                    published=time.strftime('%Y-%m-%d %H:%M:%S', e.get('published_parsed')) if e.get('published_parsed') else None,
                ))
if __name__ == '__main__':
    ingest_rss(40)
