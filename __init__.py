"""ComfyUI-IntoTheLatent-Speech — Breeze TTS 2 and Whisper nodes for ComfyUI by Into The Latent.

These nodes used to ship in ComfyUI-IntoTheLatent-Utils and keep their node IDs, so saved workflows
keep working. Node classes are registered in NODE_CLASS_MAPPINGS; their friendly labels in
NODE_DISPLAY_NAME_MAPPINGS. The pack has no front-end, so there is no WEB_DIRECTORY.
"""

from .nodes.breeze_vendor import ensure_on_path as _ensure_breeze_on_path

# The Breeze TTS model code is vendored (vendor/breeze-tts); make it importable before any node
# module that lazily imports `breeze_models` / `breeze_infer` can run.
_ensure_breeze_on_path()

from .nodes.breeze_tts_loader import ITLBreezeTTSLoader, ITLBreezeTTSUnload
from .nodes.breeze_tts_generate import (
    ITLBreezeTTSVoiceClone, ITLBreezeTTSVoiceCloneAdvanced,
    ITLBreezeTTSVoiceDesign, ITLBreezeTTSVoiceDesignAdvanced,
    ITLBreezeTTSVoiceDirection, ITLBreezeTTSVoiceDirectionAdvanced,
)
from .nodes.whisper_loader import ITLWhisperLoader
from .nodes.whisper_transcribe import ITLWhisperTranscribe

# Key MUST match each node's schema node_id.
NODE_CLASS_MAPPINGS = {
    "ITLBreezeTTSLoader": ITLBreezeTTSLoader,
    "ITLBreezeTTSUnload": ITLBreezeTTSUnload,
    "ITLBreezeTTSVoiceClone": ITLBreezeTTSVoiceClone,
    "ITLBreezeTTSVoiceCloneAdvanced": ITLBreezeTTSVoiceCloneAdvanced,
    "ITLBreezeTTSVoiceDesign": ITLBreezeTTSVoiceDesign,
    "ITLBreezeTTSVoiceDesignAdvanced": ITLBreezeTTSVoiceDesignAdvanced,
    "ITLBreezeTTSVoiceDirection": ITLBreezeTTSVoiceDirection,
    "ITLBreezeTTSVoiceDirectionAdvanced": ITLBreezeTTSVoiceDirectionAdvanced,
    "ITLWhisperLoader": ITLWhisperLoader,
    "ITLWhisperTranscribe": ITLWhisperTranscribe,
}

NODE_DISPLAY_NAME_MAPPINGS = {
    "ITLBreezeTTSLoader": "ITL Breeze TTS Loader",
    "ITLBreezeTTSUnload": "ITL Breeze TTS Unload",
    "ITLBreezeTTSVoiceClone": "ITL Breeze TTS Voice Clone",
    "ITLBreezeTTSVoiceCloneAdvanced": "ITL Breeze TTS Voice Clone Advanced",
    "ITLBreezeTTSVoiceDesign": "ITL Breeze TTS Voice Design",
    "ITLBreezeTTSVoiceDesignAdvanced": "ITL Breeze TTS Voice Design Advanced",
    "ITLBreezeTTSVoiceDirection": "ITL Breeze TTS Voice Direction",
    "ITLBreezeTTSVoiceDirectionAdvanced": "ITL Breeze TTS Voice Direction Advanced",
    "ITLWhisperLoader": "ITL Whisper Loader",
    "ITLWhisperTranscribe": "ITL Whisper Transcribe",
}

__all__ = ["NODE_CLASS_MAPPINGS", "NODE_DISPLAY_NAME_MAPPINGS"]
