from swarmauri_llm_openai import OpenaiSTT


def test_openaiaudio_import() -> None:
    assert OpenaiSTT.__name__ == "OpenaiSTT"
