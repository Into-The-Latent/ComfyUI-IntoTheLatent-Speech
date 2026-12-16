# The pack registers exactly the ten speech nodes — part of ComfyUI-IntoTheLatent-Speech. GPL-3.0.
# The IDs and names are the ones these nodes had in ComfyUI-IntoTheLatent-Utils, so saved workflows
# keep working. Loads the pack's __init__.py like ComfyUI does; only runs inside a ComfyUI checkout.
import importlib.util
import os
import sys

import pytest

pytest.importorskip("comfy_api")  # only runs inside a ComfyUI environment

EXPECTED = {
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


@pytest.fixture
def root():
    repo_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    spec = importlib.util.spec_from_file_location(
        "itl_speech_pack", os.path.join(repo_root, "__init__.py"), submodule_search_locations=[repo_root]
    )
    module = importlib.util.module_from_spec(spec)
    sys.modules["itl_speech_pack"] = module
    try:
        spec.loader.exec_module(module)
        yield module
    finally:
        for name in [n for n in sys.modules if n == "itl_speech_pack" or n.startswith("itl_speech_pack.")]:
            del sys.modules[name]


def test_pack_registers_exactly_the_speech_nodes(root):
    assert root.NODE_DISPLAY_NAME_MAPPINGS == EXPECTED
    assert set(root.NODE_CLASS_MAPPINGS) == set(EXPECTED)
    assert all(cls.define_schema().node_id == key for key, cls in root.NODE_CLASS_MAPPINGS.items())


def test_pack_has_no_front_end(root):
    assert not hasattr(root, "WEB_DIRECTORY")
