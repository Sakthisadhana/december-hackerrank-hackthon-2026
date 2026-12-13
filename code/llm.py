"""Gemini wrapper: one shared client, a global requests-per-minute limiter, retries, and clean handling of the free daily quota."""
import os, re, threading, time
from google import genai
from google.genai import errors


class DailyQuotaExhausted(Exception):
    """The free-tier daily request limit is used up. Wait for the reset (or switch model) and rerun; finished cases are cached."""


_client = None
_lock = threading.Lock()
_next_slot = 0.0
RPM = float(os.environ.get("ORCH_RPM", "10"))  # keep at or below your model's free requests-per-minute


def client():
    global _client
    if _client is None:
        key = os.environ.get("GEMINI_API_KEY") or os.environ.get("GOOGLE_API_KEY")
        if not key:
            raise SystemExit("GEMINI_API_KEY is not set. In PowerShell run:  $env:GEMINI_API_KEY=\"your_key\"")
        _client = genai.Client(api_key=key)
    return _client


def _throttle():
    global _next_slot
    with _lock:
        now = time.monotonic()
        wait = max(0.0, _next_slot - now)
        _next_slot = max(now, _next_slot) + 60.0 / RPM
    if wait:
        time.sleep(wait)


def generate(model, contents, config):
    last = ""
    for attempt in range(8):
        _throttle()
        try:
            return client().models.generate_content(model=model, contents=contents, config=config)
        except errors.APIError as e:
            code, last = getattr(e, "code", None), str(e)
            if code == 429:
                if re.search(r"PerDay|per day|daily", last, re.I):
                    raise DailyQuotaExhausted(last[:300])
                m = re.search(r"retry in ([\d.]+)s", last) or re.search(r"retryDelay'?\"?: ?'?\"?(\d+)s", last)
                time.sleep((float(m.group(1)) if m else 15 * (attempt + 1)) + 1)
                continue
            if code in (500, 502, 503, 504):
                time.sleep(5 * (attempt + 1))
                continue
            raise
    raise RuntimeError("Gemini kept failing after retries: " + last[:200])
