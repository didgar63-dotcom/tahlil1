from fastapi import APIRouter
from sqlalchemy import text
router = APIRouter()
@router.get('/health')
async def health():
    return {'status': 'ok'}
@router.get('/posts/recent')
async def posts_recent(limit: int = 20):
    from app.db import _engine
    with _engine.connect() as conn:
        res = conn.execute(text('SELECT id, source, title, content, published_at FROM posts ORDER BY published_at DESC NULLS LAST LIMIT :l'), {'l': limit}).mappings().all()
        return {'count': len(res), 'items': [dict(r) for r in res]}
@router.get('/signals/latest')
async def latest_signals():
    from app.db import _engine
    with _engine.connect() as conn:
        rows = conn.execute(text('SELECT id, topic, recommendation, strength, reason, created_at FROM signals ORDER BY created_at DESC LIMIT 5')).mappings().all()
        return {'count': len(rows), 'items': [dict(r) for r in rows]}
