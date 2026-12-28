# colab-uncensored-ai — Image Studio (`Diffusers` + `Gradio` on Google Colab Tesla T4)

> **Status:** Tested & working end-to-end on Google Colab Tesla T4 (`Text to Image`, `Image to Image`, and `Inpainting`).
> Written in plain language so anyone (human or AI agent) can understand **what each feature does**, **why we use it**, and **how to run it**.

## Plain-English Overview (What & Why)
- **Diffusers** — The Python library that downloads and runs open-weight image AI models.
- **`SG161222/RealVisXL_V5.0` (SDXL)** — A popular photorealistic open-weight image model with no built-in prompt filter in code. "SDXL" is the model architecture designed for sharp `1024x1024` images.
- **Gradio** — Creates the simple point-and-click webpage (tabs, sliders, brush editor) and gives you a temporary **`https://xxxx.gradio.live`** link so you can use it from any browser.
- **`FP16` (not `FP8`)** — The number precision used to store the model in memory. Tesla T4 supports fast **`FP16`**, not newer `FP8`, so `FP16` gives the best speed and compatibility.
- **Weight reuse (`from_pipe`)** — Cell 3 shares the already-loaded model between all 3 tabs so the ~7 GB model is **not** downloaded or loaded into VRAM twice.

```mermaid
flowchart TD
    C1["Cell 1: Check T4 GPU & Install Packages"] --> C2["Cell 2: Load RealVisXL V5.0 once (FP16 + VAE Slicing)"]
    C2 --> C3["Cell 3: Share Weights via from_pipe & Start Gradio"]
    C3 --> T1["Tab 1: Text to Image (New image from prompt)"]
    C3 --> T2["Tab 2: Image to Image (Restyle uploaded image)"]
    C3 --> T3["Tab 3: Inpainting (Brush spot to replace)"]
    T1 & T2 & T3 --> LINK["Open gradio.live link in Browser"]
    LINK --> SAVE["Save images locally → Disconnect Colab Runtime"]
```

## Hardware Context
- **Local PC:** Windows 11, **AMD Radeon(TM) Graphics** (**512 MB** dedicated VRAM), **15.39 GB** usable RAM.
  - *Can image generation run locally on CPU?* Technically yes (e.g. lightweight SD 1.5 + LCM / FastSD CPU at `512x512` takes ~30s–2 min), but SDXL `1024x1024` takes ~5–15+ min per image on CPU. Use Colab T4 for practical speed and quality.
- **Google Colab Runtime:** **Tesla T4 GPU** (`14.56 GB` VRAM, Turing architecture).
  - *Important:* Disconnect the `chat` Colab runtime before starting this notebook so you don't run two GPUs at once and double-burn monthly CCUs.

## Files & The 3 Tabs (When to Use Each)
- `Colab_Image_Gen.ipynb` — 3-cell Colab notebook:
  - **Cell 1:** Checks GPU/VRAM and installs `diffusers`, `transformers`, `accelerate`, `safetensors`, and `gradio`.
  - **Cell 2:** Loads `SG161222/RealVisXL_V5.0` in `dtype=torch.float16` with `DPMSolverMultistepScheduler` (`use_karras_sigmas=True`, `algorithm_type="dpmsolver++"`) and `pipe.vae.enable_slicing()` (saves VRAM when decoding large images).
  - **Cell 3:** Launches a **3-tab Gradio Web UI** (`share=True`) reusing the loaded `pipe`:
    1. **Text to Image** — Create a brand-new picture purely from a text description. Choose from size presets (`1024x1024`, `896x1152`, `1152x896`, `768x1344`).
    2. **Image to Image** — Upload an existing photo and restyle or transform the whole picture based on your prompt and the `Strength` slider.
    3. **Inpainting (Brush to Edit)** — Upload an image, **paint over only the part you want to change**, and describe what should replace just that brushed spot. The rest of the photo stays untouched.

## Quick Start
1. Upload `Colab_Image_Gen.ipynb` to [Google Colab](https://colab.research.google.com/).
2. Set **Runtime → Change runtime type → Python 3 → T4 GPU → Save**.
3. Run **Cells 1 → 3** in order.
4. Click the printed **`https://xxxx.gradio.live`** link.
5. **Save images you like** (right-click → Save image / download icon) before disconnecting, since `/content/outputs/` is deleted when the Colab VM shuts down.
6. **When done:** Run **Runtime → Disconnect and delete runtime** to preserve your 200 monthly Google AI Pro CCUs.

## Controls Explained (In Simple Language)
- **Prompt:** Describe *what you want to see* as a clear visual scene (lighting, setting, objects, style). SDXL understands descriptive scenes much better than short reversed phrases (e.g., write *"a giant monster banana with teeth biting a tiny human"* instead of *"banana eat human"*).
- **Negative Prompt:** List things you want the AI to *avoid* (e.g., `blurry, low quality, distorted, bad anatomy, watermark, text, logo`).
- **Steps (`25–30` recommended):** How many refinement passes the AI makes. Higher = cleaner detail, slightly slower; above 30 gives diminishing returns.
- **CFG / Guidance (`5.5` for natural photos, `6.5–7.0` for stricter prompts):** How strictly the AI obeys your prompt. Avoid `>9` (colors look harsh or over-saturated).
- **Seed (`-1` = random):** The starting "random number" for the image. Leave at `-1` for fresh results, or copy a seed number from the Info box to recreate or tweak the same composition.
- **Strength (`Image to Image`):** How much to change the uploaded photo — `0.2–0.35` subtle tweak · `0.5–0.65` noticeable restyle · `0.75–0.9` major transformation.
- **Strength (`Inpainting`):** Default `0.85` cleanly replaces the brushed area while keeping everything else untouched.

## Known Gotchas & Fixes (Already Applied)
1. **Harmless pip warning in Cell 1:**
   - `datasets 5.0.1 requires huggingface-hub<2.0,>=0.25.0, but you have huggingface-hub 2.8.0` — safe to ignore; `datasets` is not used.
2. **`AttributeError: 'StableDiffusionXLPipeline' object has no attribute 'enable_vae_slicing'`:**
   - Newer `diffusers` moved this method to **`pipe.vae.enable_slicing()`**. Already fixed in `Colab_Image_Gen.ipynb`.
3. **Deprecation warnings (`torch_dtype`, `safety_checker`, `requires_safety_checker`):**
   - Already switched to `dtype=torch.float16` and removed the unused SDXL safety-checker kwargs.
4. **`torchao` / `HF_TOKEN` warnings:**
   - Informational only; model downloads and runs normally on T4 without them.

## Other Open-Weight Models Suitable for Tesla T4 (14.56 GB VRAM)
- **SDXL / RealVisXL (`SG161222/RealVisXL_V5.0`)** — ~7–8 GB FP16 (default, fast photorealism).
- **Pony / Illustrious (SDXL-based)** — ~7–8 GB FP16 (anime/illustration & huge LoRA ecosystem).
- **Z-Image-Turbo (~6B)** — ~8–12 GB (fast generation).
- **Chroma (~8.9B, open FLUX-based)** — ~10–14 GB in **GGUF Q4/Q5** (best via **ComfyUI**).
- **FLUX.1 [dev] / [schnell] (~12B)** — ~11–13 GB in **GGUF Q4** with quantized T5 encoder (best via **ComfyUI**).

## Privacy & Responsible Use
- Although `RealVisXL_V5.0` has no built-in prompt filter in code, Colab runs on **Google's cloud servers** and `gradio.live` relays traffic through Gradio's servers.
- Do not upload sensitive personal/confidential data, keep the `gradio.live` link private, and keep edits/generations legal, consensual, and within Google Colab's Terms of Service.
