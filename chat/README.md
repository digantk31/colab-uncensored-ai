# colab-uncensored-ai — Chat (`Ollama` on Google Colab Tesla T4)

> **Status:** Tested & working end-to-end (PC browser UI ↔ Cloudflare Tunnel ↔ Colab Tesla T4 Ollama).
> Written in plain language so anyone (human or AI agent) can understand **what each part does**, **why it is here**, and **how to run it**.

## Plain-English Overview (What & Why)
- **Ollama** — The program that downloads, loads, and runs text AI models on the GPU. We use it because it handles setup automatically and exposes a simple API.
- **Google Colab (Tesla T4 GPU)** — A cloud computer with **14.56 GB of graphics memory (VRAM)**. Your local PC only has 512 MB of dedicated VRAM, so running a smart AI model on Colab is dramatically faster.
- **Cloudflare Tunnel (`trycloudflare.com`)** — Creates a **temporary, private web link** from your Colab session to your PC so your browser can talk to Ollama without installing server software or opening router ports.
- **`chat.html` + `Start_Chat.bat`** — A lightweight, single-file chat screen that runs straight from your PC (no external CDN downloads, no account needed). `Start_Chat.bat` simply opens it in your real browser (Chrome/Edge).
- **Abliterated / Uncensored models** — Models whose built-in refusal weights have been reduced/removed.
- **`8b` vs `14b`:** The number of *billion parameters* (roughly, brain size). **`8b`** is smaller and faster; **`14b`** is smarter and better at nuance, but uses more VRAM and replies slightly slower.

```mermaid
flowchart TD
    C1["Cell 1: Check T4 GPU, VRAM & Disk"] --> C2["Cell 2: Install & Start Ollama (127.0.0.1:11434)"]
    C2 --> C3["Cell 3: Pull & Test Model (e.g. qwen3-abliterated:8b)"]
    C3 --> C4["Cell 4: Start Cloudflare Tunnel (keep running)"]
    C4 -->|"Prints temporary trycloudflare.com URL"| UI["Your PC: Double-click Start_Chat.bat (chat.html)"]
    C4 -->|"Optional"| CLI["Terminal: test_colab_llm.py"]
    C4 -->|"Optional (/v1)"| OAI["OpenAI-compatible Apps (OpenCode, Continue)"]
```

## Local PC & Cloud Hardware Context
- **Local PC:** Windows 11, **AMD Radeon(TM) Graphics** (**512 MB** dedicated VRAM), **15.39 GB** usable RAM.
- **Google Colab Plan:** Google AI Pro (**200 CCUs/month** — monthly GPU usage credits).
- **Available Colab Runtime:** **Tesla T4 GPU** (`14.56 GB` VRAM / `15360 MiB`, `112.5 GB` free disk).
  - *Note:* `L4`, `A100`, `H100`, and `G4` are locked behind Google AI Ultra.
  - *Do NOT choose `v5e-1 TPU`*: Ollama / `llama.cpp` / GGUF models require NVIDIA CUDA and will silently fall back to slow CPU mode on a TPU.

## Files in This Folder (And Why Each Exists)
- `Colab_Ollama_LLM.ipynb` — Google Colab notebook (runs on Google's cloud GPU):
  - **Cell 1:** Checks which GPU, VRAM, and disk space Colab gave you.
  - **Cell 2:** Installs `zstd`, `pciutils`, and Ollama, then starts the Ollama server locally inside Colab (`OLLAMA_HOST=127.0.0.1:11434`, `OLLAMA_ORIGINS=*`).
  - **Cell 3:** Downloads (`pulls`) and runs a quick test on your chosen `MODEL_NAME`.
  - **Cell 4:** Downloads `cloudflared` via `curl -fsSL` and opens the temporary tunnel with `--http-host-header 127.0.0.1:11434`.
- `chat.html` — Standalone, zero-CDN, XSS-safe browser chat UI with a built-in Markdown renderer (headings, bold/italic/strikethrough, lists, blockquotes, links, fenced code blocks with Copy button, and collapsible `<think>...</think>` reasoning boxes).
- `Start_Chat.bat` — Double-click launcher that opens `chat.html` in your default system browser (Chrome/Edge).
- `test_colab_llm.py` — Optional zero-dependency Python terminal chat client (uses stdlib `urllib.request`) if you prefer chatting in a command prompt instead of a browser.

## Verified Models for Tesla T4 (14.56 GB VRAM)
| Model Tag | Size / VRAM | Best For |
|---|---|---|
| **`huihui_ai/qwen3-abliterated:8b`** *(default)* | ~5–6 GB | Fast replies, abliterated/uncensored, verified working |
| **`huihui_ai/qwen3-abliterated:14b`** | ~9 GB | Smarter reasoning, abliterated/uncensored, slightly slower |
| **`qwen2.5:14b`** | ~9 GB (`9163 MiB` used / `5750 MiB` free) | Verified 100% GPU; strong general & coding chat |

- **Avoid 30B–35B Q4 models on T4** — they exceed 14.56 GB VRAM, spill over to system RAM, and become very slow.
- **Note on `Q4` / `GGUF`:** Compressed model formats that fit large AIs into smaller GPU memory with minimal quality loss.

## Step-by-Step Setup
1. Upload `Colab_Ollama_LLM.ipynb` to [Google Colab](https://colab.research.google.com/).
2. Set **Runtime → Change runtime type → Python 3 → T4 GPU → Save**.
3. Run **Cell 1** and **Cell 2**.
4. In **Cell 3**, confirm `MODEL_NAME` (default: `huihui_ai/qwen3-abliterated:8b`), pull it, and run the quick test.
5. Run **Cell 4** and **keep it running**. Copy the printed `https://<random>.trycloudflare.com` URL.
6. Double-click **`Start_Chat.bat`** (opens `chat.html` in your real browser). Paste the new tunnel URL into the top bar, confirm the model name matches Cell 3, and start chatting.

### Terminal Alternative
```powershell
python test_colab_llm.py https://<your-id>.trycloudflare.com huihui_ai/qwen3-abliterated:8b
```

### OpenAI-Compatible Clients (e.g. OpenCode, VS Code Continue)
Many AI apps let you plug in a custom server using the OpenAI format:
- **Base URL:** `https://<your-id>.trycloudflare.com/v1`
- **API Key:** `ollama` *(any dummy text — Ollama doesn't check a password)*
- **Model:** exact `MODEL_NAME` pulled in Cell 3

## Known Gotchas & Fixes (Already Solved)
1. **First-time cold load timeout (`timeout=180`):**
   - `qwen2.5:14b` took **109.82s** to cold-start `llama-server` on first load, causing Cell 3's 180s timeout to expire. Once loaded, subsequent replies took `<1s`.
   - Fix: If Cell 3 times out on first load, check `!ollama ps` and simply re-run the prompt.
2. **Cloudflare Tunnel exiting silently in 1s:**
   - The original Python `subprocess.Popen` wrapper hid `cloudflared` errors.
   - Fix: Cell 4 now uses `curl -fsSL` directly and runs `cloudflared` inline with `--http-host-header 127.0.0.1:11434` so Ollama accepts tunneled requests and live output is visible.
3. **`Error: Failed to fetch` inside editor/IDE preview tab:**
   - Opening `chat.html` inside an embedded IDE/webview preview blocks external network fetches.
   - Fix: Always open `chat.html` in a real browser (Chrome/Edge) via **`Start_Chat.bat`**. Verified tunnel CORS returns `HTTP 204` with `Access-Control-Allow-Origin: *`.
4. **Abliterated model claiming "I have filters":**
   - Normal behavior: abliteration modifies internal refusal weights, not the model's self-description text. Verify the loaded model via the top bar of `chat.html` or `!ollama list` in Colab.
5. **Ephemeral URLs & idle shutdown:**
   - Each Colab session generates a **brand-new** `trycloudflare.com` URL.
   - Ollama unloads idle models after ~5 minutes; the next prompt reloads automatically.
   - Always run **Runtime → Disconnect and delete runtime** when finished to preserve monthly CCUs.
6. **Security:**
   - Do not share or commit an active `trycloudflare.com` URL.
   - Avoid giving uncensored/abliterated models automatic shell execution over untrusted files/websites (prompt injection risk).
