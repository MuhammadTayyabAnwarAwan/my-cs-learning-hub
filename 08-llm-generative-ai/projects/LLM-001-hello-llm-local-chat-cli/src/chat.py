"""LLM-001 Hello LLM: local chat CLI using Ollama (free, runs on your PC).

Setup:
  1. Install Ollama from https://ollama.com/ and run:  ollama pull llama3.2:1b
  2. python src/chat.py --model llama3.2:1b
Commands inside the chat: /reset clears history, /quit exits.
Uses only the Python standard library. No API keys needed.
"""
import argparse
import json
import sys
import time
import urllib.error
import urllib.request

DEFAULT_URL = "http://localhost:11434/api/chat"


def build_payload(model: str, messages: list[dict], temperature: float) -> dict:
    return {"model": model, "messages": messages, "stream": False, "options": {"temperature": temperature}}


def ask(url: str, payload: dict, timeout: float = 120) -> tuple[str, dict]:
    req = urllib.request.Request(url, data=json.dumps(payload).encode(), headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        data = json.loads(resp.read())
    return data["message"]["content"], {k: data.get(k) for k in ("eval_count", "eval_duration", "prompt_eval_count")}


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="Chat with a local LLM via Ollama")
    ap.add_argument("--model", default="llama3.2:1b")
    ap.add_argument("--system", default="You are a concise, helpful tutor for a computer science student.")
    ap.add_argument("--temperature", type=float, default=0.7)
    ap.add_argument("--url", default=DEFAULT_URL)
    a = ap.parse_args(argv)
    history = [{"role": "system", "content": a.system}]
    print(f"Chatting with {a.model} (temperature {a.temperature}). /reset or /quit")
    while True:
        try:
            user = input("you> ").strip()
        except (EOFError, KeyboardInterrupt):
            return 0
        if user in ("/quit", "/exit"):
            return 0
        if user == "/reset":
            history = history[:1]
            print("(history cleared)")
            continue
        if not user:
            continue
        history.append({"role": "user", "content": user})
        start = time.time()
        try:
            answer, stats = ask(a.url, build_payload(a.model, history, a.temperature))
        except urllib.error.URLError:
            print("Cannot reach Ollama. Is it running? Start it and try again.", file=sys.stderr)
            history.pop()
            continue
        history.append({"role": "assistant", "content": answer})
        tokens = stats.get("eval_count") or 0
        secs = time.time() - start
        print(f"llm> {answer}\n   [{tokens} tokens in {secs:.1f}s]")


if __name__ == "__main__":
    sys.exit(main())
