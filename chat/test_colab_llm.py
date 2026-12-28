"""
Simple terminal chat client for your Google Colab-hosted Ollama LLM.
Zero third-party dependencies (uses Python stdlib only).

Usage:
    python test_colab_llm.py https://<your-id>.trycloudflare.com huihui_ai/qwen3-abliterated:8b
"""

import json
import sys
import urllib.error
import urllib.request


def chat(base_url: str, model: str) -> None:
    endpoint = base_url.rstrip("/") + "/api/chat"
    history = []

    print(f"Connected to {endpoint} using model '{model}'")
    print("Type 'exit' or 'quit' to stop.\n")

    while True:
        try:
            user_input = input("You: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nExiting.")
            break

        if not user_input:
            continue
        if user_input.lower() in {"exit", "quit"}:
            break

        history.append({"role": "user", "content": user_input})
        payload = json.dumps({
            "model": model,
            "messages": history,
            "stream": False,
        }).encode("utf-8")

        req = urllib.request.Request(
            endpoint,
            data=payload,
            headers={"Content-Type": "application/json"},
            method="POST",
        )

        try:
            with urllib.request.urlopen(req, timeout=180) as resp:
                data = json.loads(resp.read().decode("utf-8"))
                reply = data.get("message", {}).get("content", "").strip()
                print(f"\nAI: {reply}\n")
                history.append({"role": "assistant", "content": reply})
        except urllib.error.HTTPError as e:
            body = e.read().decode("utf-8", errors="replace")
            print(f"\nHTTP Error {e.code}: {body}\n")
            history.pop()
        except Exception as e:
            print(f"\nError: {e}\n")
            history.pop()


def main() -> None:
    if len(sys.argv) < 2:
        print("Usage: python test_colab_llm.py <CLOUDFLARE_URL> [MODEL_NAME]")
        print("Example: python test_colab_llm.py https://abc-xyz.trycloudflare.com huihui_ai/qwen3-abliterated:8b")
        sys.exit(1)

    base_url = sys.argv[1]
    model = sys.argv[2] if len(sys.argv) >= 3 else "huihui_ai/qwen3-abliterated:8b"
    chat(base_url, model)


if __name__ == "__main__":
    main()
