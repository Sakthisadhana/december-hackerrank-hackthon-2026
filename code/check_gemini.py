"""python code/check_gemini.py  -> checks your key, lists Gemini models you can use, and makes one tiny test call."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import llm
from config import MODEL
c = llm.client()
names = sorted(m.name.replace("models/", "") for m in c.models.list() if "generateContent" in (m.supported_actions or []))
print("Models you can use (look for 'flash' / 'flash-lite'):")
for n in names:
    if "gemini" in n: print("  ", n)
print("\nTesting model:", MODEL)
r = llm.generate(MODEL, "Reply with the single word: ready", None)
print("Model replied:", (r.text or "").strip())
print("\nOK. Your key works. If the model name above was rejected, run:  $env:ORCH_MODEL=\"<a name from the list>\"")
