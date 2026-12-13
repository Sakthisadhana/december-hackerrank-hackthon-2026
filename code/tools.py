"""Tools the agent can call besides the as_of-safe evidence/SQL layer."""
import ast, base64, math, operator, re
from config import DATASET

def read_brief(campaign_id: str):
    d = DATASET / "campaign_briefs"
    for p in sorted(d.glob("*.md")):
        t = p.read_text(errors="replace")
        if f"`{campaign_id}`" in t:
            return {"file": p.name, "brief": t[:12000]}
    return {"error": f"no brief for {campaign_id}"}

def _media(path):
    for base in (DATASET, DATASET / "media"):
        p = base / path
        if p.exists(): return p

def inspect_creative(db, ad_id: str, at_seconds=None):
    """Returns (info, content_blocks). Images are shown directly; videos as frames at the requested
    seconds (default: 0, 1, 3, 5, 8). The frame list is labelled with timestamps for citation."""
    rows = db.rows("SELECT ad_id, ad_source, brand, cta, media_path, ad_copy FROM ads WHERE ad_id=?", (ad_id,))
    if not rows: return {"error": f"unknown ad {ad_id}"}, []
    a = rows[0]; info = {k: a[k] for k in ("ad_id", "ad_source", "brand", "cta", "ad_copy", "media_path")}
    if not a["media_path"]: info["media"] = "text-only ad (no attachment)"; return info, []
    p = _media(a["media_path"])
    if not p: info["media"] = "file missing"; return info, []
    ext = p.suffix.lower(); blocks = []
    mt = {".png": "image/png", ".jpg": "image/jpeg", ".jpeg": "image/jpeg", ".webp": "image/webp"}.get(ext)
    if mt:
        blocks.append({"type": "image", "source": {"type": "base64", "media_type": mt, "data": base64.b64encode(p.read_bytes()).decode()}})
        info["media"] = "image shown"
    else:
        try:
            import cv2
            cap = cv2.VideoCapture(str(p)); fps = cap.get(cv2.CAP_PROP_FPS) or 0; n = cap.get(cv2.CAP_PROP_FRAME_COUNT) or 0
            dur = n / fps if fps else 0; info["duration_s"] = round(dur, 1); shown = []
            for s in (at_seconds or [0, 1, 3, 5, 8]):
                if dur and s > dur: continue
                cap.set(cv2.CAP_PROP_POS_MSEC, s * 1000); ok, fr = cap.read()
                if ok:
                    h, w = fr.shape[:2]; sc = 640 / max(h, w)
                    if sc < 1: fr = cv2.resize(fr, (int(w * sc), int(h * sc)))
                    _, buf = cv2.imencode(".jpg", fr)
                    blocks.append({"type": "text", "text": f"frame at {s}s:"})
                    blocks.append({"type": "image", "source": {"type": "base64", "media_type": "image/jpeg", "data": base64.b64encode(buf).decode()}})
                    shown.append(s)
            info["media"] = f"video frames shown at seconds {shown}"
        except ImportError:
            info["media"] = "video; install opencv-python-headless to see frames. Use video_segments for timestamps."
    return info, blocks

def compare_rates(success_a, n_a, success_b, n_b):
    """Two-proportion z-test and 95% CI for a - b."""
    if min(n_a, n_b) <= 0: return {"error": "n must be > 0"}
    pa, pb = success_a / n_a, success_b / n_b
    pp = (success_a + success_b) / (n_a + n_b)
    se0 = math.sqrt(pp * (1 - pp) * (1 / n_a + 1 / n_b)) or 1e-12
    z = (pa - pb) / se0; p = math.erfc(abs(z) / math.sqrt(2))
    se = math.sqrt(pa * (1 - pa) / n_a + pb * (1 - pb) / n_b)
    return {"rate_a": pa, "rate_b": pb, "diff": pa - pb, "ci95": [pa - pb - 1.96 * se, pa - pb + 1.96 * se],
            "p_value": p, "supports_difference": p < 0.05,
            "note": "Small samples rarely support a winner; say so and propose a test instead of over-claiming."}

_OPS = {ast.Add: operator.add, ast.Sub: operator.sub, ast.Mult: operator.mul, ast.Div: operator.truediv,
        ast.Pow: operator.pow, ast.USub: operator.neg, ast.Mod: operator.mod}
def calc(expression: str):
    """Safe arithmetic (numbers, + - * / ** %, parentheses, round/min/max/abs/sum)."""
    funcs = {"round": round, "min": min, "max": max, "abs": abs, "sum": sum}
    def ev(n):
        if isinstance(n, ast.Constant) and isinstance(n.value, (int, float)): return n.value
        if isinstance(n, ast.BinOp) and type(n.op) in _OPS: return _OPS[type(n.op)](ev(n.left), ev(n.right))
        if isinstance(n, ast.UnaryOp) and type(n.op) in _OPS: return _OPS[type(n.op)](ev(n.operand))
        if isinstance(n, (ast.List, ast.Tuple)): return [ev(x) for x in n.elts]
        if isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and n.func.id in funcs:
            return funcs[n.func.id](*[ev(a) for a in n.args])
        raise ValueError("unsupported expression")
    try: return {"result": ev(ast.parse(expression, mode="eval").body)}
    except Exception as e: return {"error": str(e)}
