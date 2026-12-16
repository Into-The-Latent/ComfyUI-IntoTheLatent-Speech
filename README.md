# ComfyUI-IntoTheLatent-Speech

Speech nodes for ComfyUI by Into The Latent:

- **Breeze TTS 2**: text to speech, with voice cloning, voice design and voice direction.
- **Whisper**: speech to text (transcription).

These nodes used to be part of
[ComfyUI-IntoTheLatent-Utils](https://github.com/Into-The-Latent/ComfyUI-IntoTheLatent-Utils) and now
live in this pack of their own. They kept their names and node IDs, so workflows you saved with the
Utils pack open and run unchanged once this pack is installed. Models you already downloaded stay in
`models/breeze_tts` and `models/whisper` and are used as they are; nothing is downloaded again.

> ℹ️ **Published for reference.** Issues are disabled and pull requests are closed automatically —
> this repo doesn't accept contributions, and no support is provided. You're welcome to fork and
> adapt it under the GPL-3.0 license.

## Installation

This pack is installed from GitHub. It is not in the ComfyUI Manager's node list.

**1. Put the pack into ComfyUI's `custom_nodes` folder.**

With Git: open a terminal (on Windows: a command prompt) in the folder `ComfyUI/custom_nodes` and run

```bash
git clone https://github.com/Into-The-Latent/ComfyUI-IntoTheLatent-Speech
```

Without Git: on this GitHub page click **Code → Download ZIP**, unpack the ZIP into
`ComfyUI/custom_nodes` and rename the unpacked folder from `ComfyUI-IntoTheLatent-Speech-main` to
`ComfyUI-IntoTheLatent-Speech`. Check the result: the file `requirements.txt` must sit directly in
`ComfyUI/custom_nodes/ComfyUI-IntoTheLatent-Speech`. Windows' "Extract All" often adds one more folder
level (`ComfyUI-IntoTheLatent-Speech-main` inside `ComfyUI-IntoTheLatent-Speech-main`); in that case
move the inner folder up into `custom_nodes`, rename it and delete the empty outer one.

**2. Install the requirements with ComfyUI's own Python.**

*ComfyUI portable* (the Windows download with the folder `python_embeded`): open a command prompt in
the folder that holds `python_embeded` (it also holds the folder `ComfyUI`) and run

```bat
python_embeded\python.exe -m pip install -r ComfyUI\custom_nodes\ComfyUI-IntoTheLatent-Speech\requirements.txt
```

*ComfyUI with a virtual environment* (a folder `venv` or `.venv` in your ComfyUI folder): activate it
first, the way you do before starting ComfyUI, for example `venv\Scripts\activate` on Windows or
`source venv/bin/activate` on Linux and macOS. Then, still in the ComfyUI folder, go into the pack's
folder and install:

```bash
cd custom_nodes/ComfyUI-IntoTheLatent-Speech
pip install -r requirements.txt
```

The install never changes your torch: the pack lists no torch at all, so your CUDA build stays exactly
as it is.

**3. Restart ComfyUI.** The nodes are under *Into The Latent → audio*.

### Installing with ComfyUI Manager

ComfyUI Manager can install the pack with **Install via Git URL** and the address
`https://github.com/Into-The-Latent/ComfyUI-IntoTheLatent-Speech`. It also installs the requirements
for you. This button is switched off by default. To switch it on, close ComfyUI, open the Manager's
`config.ini` (the Manager prints its path in the console when ComfyUI starts; usually
`ComfyUI/user/__manager/config.ini`) and find the line `allow_git_url_install = False` in the
`[default]` section. Change it to:

```ini
allow_git_url_install = true
```

Change the existing line; do not add a second one. Only if the line is missing, add it under
`[default]`. Older Manager versions do not know this line; there, Install via Git URL needs
`security_level = weak` (or `normal-`) in the same section instead.

Then start ComfyUI again. It only works when ComfyUI runs on your own computer (the default address
`127.0.0.1`). Restart ComfyUI once more after the install.

### The nodes are still missing

If ComfyUI still shows the Breeze TTS or Whisper nodes as missing (red), one of two things is wrong:

- **The requirements are not installed.** Do step 2 again and look for errors at the end of its
  output. When ComfyUI starts, its console then shows an import error for
  `ComfyUI-IntoTheLatent-Speech`.
- **ComfyUI was not restarted.** New node packs are only loaded when ComfyUI starts. Restart ComfyUI
  itself, not just the browser tab.

If the nodes are there but stop with a message that dependencies are missing, the requirements are
not complete either: do step 2 again.

## Nodes

### ITL Breeze TTS (Loader, Voice Clone / Design / Direction)

Text-to-speech with [Breeze TTS 2](https://github.com/breezeblue-ai/breeze-tts) (BreezeBlue, 3B,
English + Chinese). Three modes, each as a Normal and an Advanced node:

- **Voice Clone** — `reference_audio` + its exact `reference_text` → speak `text` in that voice.
- **Voice Design** — describe the voice in `instruction` ("a calm, deep male voice"); no reference.
- **Voice Direction** — reference audio + transcript + an `instruction` for tone, pace, emotion.

`reference_text` must be the clip's exact transcript — **ITL Whisper Transcribe** (below) produces it
from the reference audio.

Inline vocal events work in the text: `(laugh)`, `(sigh)`, `(clears throat)`; Chinese `[笑]`, `[叹气]`.
Advanced nodes add `temperature`, `top_k`, `top_p`, `repetition_penalty`, `max_new_tokens`
(defaults equal the Normal nodes). `cfg_scale` (Design / Direction only) defaults to 4.0; Voice
Clone has no CFG — its prompt template has no negative branch.

**First run** downloads the weights (~7.2 GB) from Hugging Face into `models/breeze_tts/Breeze-TTS-2/`.
Needs an NVIDIA GPU with about 8.5 GiB of VRAM.

**`fast_path`** on the loader is on by default. It replays the three stages that run once per audio frame
(backbone, depth decoder, codec) as captured CUDA graphs instead of sending every small step from Python.
The audio is the same: the sampled tokens are identical to the slow path for the same seed, and the memory
use is the same. Measured on an RTX 5090 on Windows with transformers 5.15, Voice Direction with CFG: 0.55 s
of work per second of speech instead of 9.6 s. The first clip after loading the model, or after a change of
Advanced sampling settings, takes about 7 s longer while the graphs are captured. It runs under ComfyUI's
default GPU memory allocator (cudaMallocAsync) and under the native one (`--disable-cuda-malloc`). Nothing is compiled, so
no compiler is needed. It runs on transformers 4.57, 5.3 and 5.15 (tested on 5.3 and 5.15). Where the
installed transformers cannot do it, the loader says so once in the console and uses the slow path.
Workflows saved with Utils versions from before `fast_path` keep it off: switch it on in the loader.

On transformers 4.57.x, reference clips over 10 seconds encode differently than in Utils versions before
1.14.1: the voice-clone encoder now applies the same attention window on every transformers version, as
transformers 5 already did.

**Freeing VRAM:** the loaded model stays resident between runs so repeated generations are fast, and
ComfyUI's own model manager cannot evict it. If an image or video model runs later in the same
workflow, turn on `unload_after` on the generate node (or wire the audio through **ITL Breeze TTS
Unload**); the next Breeze node reloads the weights (~20 s).

The model code ships inside this pack: `vendor/breeze-tts` is our fork of
`breezeblue-ai/breeze-tts` (tag `comfyui-v1.14`, Apache-2.0; provenance and re-sync steps in
`vendor/breeze-tts/VENDORED.md`), which works with transformers 4.57–5.x, so the requirements install
fetches nothing from GitHub. Requirements: transformers >= 4.57 (< 6), torch >= 2.7. **The install
never upgrades or replaces torch:** the pack declares no torch dependency at all, so your existing CUDA
build stays exactly as it is. pip may still move transformers within 4.57–5.x, and the nodes work on
all of it. If your torch is older than 2.7 the nodes say so at load time instead of pip swapping it for
a CPU-only wheel. If the nodes report that Breeze's dependencies are missing, install the requirements
as described in [Installation](#installation).

### ITL Whisper Transcribe (Loader + Audio to Text)

Speech-to-text with [OpenAI Whisper](https://github.com/openai/whisper) through `transformers`.
Two nodes:

- **ITL Whisper Loader** — picks the model (`large-v3-turbo` default, `large-v3`, `medium`,
  `small`, `base`, `tiny`) and the device (`auto` / `cuda` / `cpu`).
- **ITL Whisper Transcribe** — `AUDIO` in, transcript `STRING` out. `language` is `auto` or a
  fixed code (pick one when detection guesses wrong). `unload_after` frees the model.

Built to feed the Breeze TTS Clone / Direction nodes' `reference_text`, but it is a general
transcription node: stereo is downmixed, any sample rate is accepted, and clips longer than 30 s
are transcribed with sequential long-form decoding. Whisper's punctuation and casing are
used as-is. For Chinese, Whisper writes simplified or traditional characters depending on the
audio; check the text before using it as a Breeze transcript.

One Whisper model stays resident at a time: two loaders with different models in one workflow
reload on every run.

**First run** downloads the checkpoint from Hugging Face into `models/whisper/whisper-<model>/`
(only the safetensors + tokenizer files: `large-v3-turbo` 1.6 GB, `large-v3` 3.1 GB, `medium` 3.1 GB,
`small` 1 GB, `base` 290 MB, `tiny` 150 MB). Runs in fp16 on CUDA (`large-v3-turbo` ≈ 2 GiB VRAM,
`large-v3` ≈ 3.5 GiB) or fp32 on CPU. Whisper and Breeze can be resident together (≈ 10 GiB).

No install beyond the pack's `requirements.txt`: Whisper runs on `transformers` (>= 4.57) and
resamples with `librosa` (both in `requirements.txt`).

## License

- The node code is licensed under **GPL-3.0** — see [LICENSE](LICENSE).
- The vendored Breeze TTS model code in `vendor/breeze-tts` is **Apache-2.0**, with its own
  [LICENSE](vendor/breeze-tts/LICENSE) and the Qwen tokenizer's
  [NOTICE](vendor/breeze-tts/breeze_models/qwen_tokenizer/NOTICE).
- The **Breeze TTS 2 weights** are for *research and non-commercial use* only (BreezeBlue Research
  and Non-Commercial License). They are downloaded from Hugging Face, not shipped with this pack.
- The **Whisper weights** are **Apache-2.0**.

The Breeze TTS and Whisper nodes are original development by **Into The Latent**. Breeze TTS 2 is by
BreezeBlue, Whisper by OpenAI.

## Contact

- **📹 YouTube:** [Into The Latent](https://www.youtube.com/@IntoTheLatent)
- **📬 Newsletter:** [AI News](https://intothelatent.com/newsletter)
- **🌐 Website:** [Into The Latent](https://intothelatent.com)
- **❤️ Patreon:** [AIKnowledgeCentral](https://patreon.com/AIKnowledgeCentral)
- **📆 Book a 1-on-1 Session:** [Stable Diffusion Coaching](https://koalendar.com/e/1hr-1-on-1-stable-diffusion)
- **✉️ Email:** BeyondMatrixDevelopments@gmail.com
- **🎨 Civitai:** [Into_The_Latent](https://civitai.com/user/Into_The_Latent)
