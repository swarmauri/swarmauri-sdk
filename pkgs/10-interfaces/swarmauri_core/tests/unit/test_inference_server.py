from swarmauri_core.inference_servers import IInferenceServer


def test_lifecycle_contract():
    assert IInferenceServer.__abstractmethods__ == {
        "endpoint",
        "start",
        "stop",
    }
