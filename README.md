# colab-uncensored-ai

Two verified, ready-to-run **Google Colab GPU** setups for running open-weight **chat (text AI)** and **image generation/editing** models from a regular Windows PC with limited graphics memory (**AMD Radeon(TM) Graphics**, **512 MB** dedicated VRAM, **15.39 GB** usable RAM).

## How This Works (In Simple Words)
Running modern AI models directly on a normal laptop or PC is usually very slow because AI needs a lot of **GPU memory (VRAM)**. This project solves that without buying expensive hardware:

1. **Google Colab** lets you borrow a powerful cloud graphics card (**Tesla T4 GPU, ~14.56 GB VRAM**) from Google using a **Google AI Pro** subscription (**200 Compute Units / month** — think of them like monthly usage credits).
2. The AI model runs on Google's cloud computer.
3. A **temporary private web link** (`trycloudflare.com` for chat, `gradio.live` for images) bridges your browser on your PC to the AI running on Colab.
4. When you finish, you **disconnect the Colab runtime** so you stop spending credits.

```mermaid
flowchart LR
    PC["Your Windows PC (Browser)"]
    LINK["Temporary Private Link: trycloudflare.com / gradio.live"]
    subgraph COLAB["Google Colab (Tesla T4 GPU, 14.56 GB VRAM)"]
        CHAT["chat/: Ollama (Open-Weight LLM)"]
        IMG["image/: Diffusers + Gradio (RealVisXL V5.0)"]
    end
    PC <-->|"Prompts & Replies / Images"| LINK
    LINK <-->|"Runs on Cloud GPU"| CHAT
    LINK <-->|"Runs on Cloud GPU"| IMG
```

> Run **only one** Colab notebook at a time, and click **Runtime → Disconnect and delete runtime** when done.

## Subprojects

| Folder | What It Does | Engine / Default Model | Status |
|---|---|---|---|
| [`chat/`](./chat/README.md) | Chat with an open-weight AI in your browser (or connect coding apps via an OpenAI-compatible API) | **Ollama** (`huihui_ai/qwen3-abliterated:8b`) + Cloudflare Tunnel + standalone `chat.html` | **Verified Working** |
| [`image/`](./image/README.md) | Create and edit images using text prompts or a brush tool (`Text to Image`, `Image to Image`, `Inpainting`) | **Diffusers** (`SG161222/RealVisXL_V5.0`, SDXL FP16) + 3-tab **Gradio** web UI | **Verified Working** |

## Quick Glossary (For Beginners)
- **Open-weight model:** An AI whose files are freely available to download and run on hardware you control (instead of being locked inside a paid API).
- **Abliterated / Uncensored:** A model variant where built-in refusal filters have been reduced or removed.
- **VRAM:** Memory on a graphics card (GPU). More VRAM lets you run larger, smarter AI models.
- **CCU (Colab Compute Unit):** Google Colab's monthly credit for GPU time.
- **Cloudflare Tunnel / Gradio Link:** A temporary HTTPS address created each session so your PC can reach the AI running inside Colab.

## Important Reminders
- **Only run one Colab GPU runtime at a time** so you don't double-burn your 200 monthly compute units.
- **Disconnect when finished:** **Runtime → Disconnect and delete runtime** in Colab.
- **Privacy:** Colab runs on Google's cloud servers, and temporary links route through Cloudflare / Gradio relays. Do not send passwords, API keys, or confidential data, and keep usage responsible and within Colab's Terms of Service.
- **Keep tunnel URLs private:** Anyone with an active `trycloudflare.com` or `gradio.live` link can access your running app until you stop the cell.
