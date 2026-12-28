from swarmauri_core.prediction.IPredict import IPredict as PredictionContract


class IPredict(PredictionContract):
    """Preserve the tts family identity for prediction consumers."""
