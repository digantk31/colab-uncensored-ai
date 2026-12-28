# AGENTS.md — colab-uncensored-ai

Concise context for any AI coding assistant working in this repository.

## Hardware & Environment
- **Local PC:** Windows 11, **AMD Radeon(TM) Graphics** (**512 MB** dedicated VRAM), **15.39 GB** usable RAM.
- **Cloud GPU:** Google Colab via **Google AI Pro** (**200 CCUs/month**), **Tesla T4 GPU** (`14.56 GB` VRAM, Turing — **no native FP8**, use **`FP16`** or **`GGUF`**).
- **Locked/Avoid:** `L4`/`A100`/`H100`/`G4` require Google AI Ultra. Never pick `v5e-1 TPU` for Ollama/GGUF (requires CUDA).

## Subprojects (Read Before Editing)
- [`chat/README.md`](./chat/README.md) — **Verified working** Ollama LLM (`huihui_ai/qwen3-abliterated:8b` / `:14b`, `qwen2.5:14b`) + Cloudflare Tunnel (`--http-host-header 127.0.0.1:11434`) + standalone Markdown UI (`chat.html`, open via `Start_Chat.bat` in a real browser, NOT an IDE preview tab).
- [`image/README.md`](./image/README.md) — **Verified working** `SG161222/RealVisXL_V5.0` (SDXL `dtype=torch.float16`, `pipe.vae.enable_slicing()`) + 3-tab Gradio UI (`Text to Image`, `Image to Image`, `Inpainting`).

## Rules
- Never run both Colab notebooks simultaneously (saves monthly CCUs); remind the user to disconnect runtimes when done.
- Keep `chat.html` zero-CDN, XSS-safe, and self-contained.
- Keep `Colab_Image_Gen.ipynb` Cell 3 reusing the already-loaded `pipe` (`AutoPipelineForImage2Image.from_pipe` / `AutoPipelineForInpainting.from_pipe`) so weights are not downloaded twice.
- Do not commit or hardcode secret tokens; remind users to keep temporary `trycloudflare.com` and `gradio.live` URLs private.
