import re
POS_LEX = set(["رشد","سود","مثبت","افزایش","صعود"]) 
NEG_LEX = set(["ریزش","ضرر","منفی","افت","کاهش","سقوط","بحران","خسارت"]) 
URL_RE = re.compile(r"https?://\\S+|www\\.\\S+")
USER_RE = re.compile(r"@\\w+")
AR_KAF = '\u0643'; FA_KAF = '\u06A9'
AR_ALEF_MAKSURA = '\u0649'; FA_YEH = '\u06CC'
def normalize(text: str) -> str:
    if not text: return ''
    t = URL_RE.sub(' ', text)
    t = USER_RE.sub(' ', t)
    t = t.replace(AR_KAF, FA_KAF).replace(AR_ALEF_MAKSURA, FA_YEH)
    t = re.sub(r"\\s+", ' ', t).strip()
    return t
