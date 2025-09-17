import os, logging
from sqlalchemy import create_engine, text
try:
    from transformers import pipeline, AutoTokenizer, AutoModelForSequenceClassification
except Exception:
    pipeline = None
DB_URL = os.getenv('DATABASE_URL')
MODEL_NAME = os.getenv('SENTIMENT_MODEL', 'HooshvareLab/bert-fa-base-uncased-sentiment')
FALLBACK = os.getenv('FALLBACK_ENABLED', '1') == '1'
engine = create_engine(DB_URL, pool_pre_ping=True)
log = logging.getLogger('didgar.worker')
def load_hf():
    try:
        tok = AutoTokenizer.from_pretrained(MODEL_NAME)
        mdl = AutoModelForSequenceClassification.from_pretrained(MODEL_NAME)
        return pipeline('sentiment-analysis', model=mdl, tokenizer=tok)
    except Exception as e:
        log.warning('HF load failed: %s', e)
        return None
HF_PIPE = load_hf()
def rule_based(txt):
    POS={'رشد','سود','مثبت','افزایش','صعود'}
    NEG={'ریزش','افت','کاهش','سقوط','بحران'}
    p=sum(w in txt for w in POS)
    n=sum(w in txt for w in NEG)
    if p==0 and n==0:
        return 0.0, 0.5, 'rule'
    s=(p-n)/max(1,(p+n))
    return float(s), min(1.0, 0.6+abs(s)*0.4), 'rule'
def run(batch=200):
    with engine.begin() as conn:
        rows = conn.execute(text("""
          SELECT id, content FROM posts
          WHERE id NOT IN (SELECT post_id FROM sentiments)
          ORDER BY inserted_at DESC
          LIMIT :b
        """), {'b': batch}).mappings().all()
        for r in rows:
            txt = (r['content'] or '')[:800]
            label, score, model = None, None, None
            if HF_PIPE:
                try:
                    out = HF_PIPE(txt)[0]
                    lbl = out.get('label','NEU'); sc=float(out.get('score',0.5))
                    if lbl.upper().startswith('POS'): val=1.0
                    elif lbl.upper().startswith('NEG'): val=-1.0
                    else: val=0.0
                    label, score, model = val, sc, MODEL_NAME
                except Exception:
                    pass
            if label is None and FALLBACK:
                label, score, model = rule_based(txt)
            conn.execute(text('INSERT INTO sentiments(post_id, score, confidence, model_name) VALUES (:p,:s,:c,:m)'), {'p': r['id'], 's': label, 'c': score, 'm': model})
if __name__ == '__main__':
    run(500)
