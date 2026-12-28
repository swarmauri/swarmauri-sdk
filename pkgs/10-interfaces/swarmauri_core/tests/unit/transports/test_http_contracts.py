from swarmauri_core.transports import IHttpRetryPolicy, IManagedHttpClient


def test_http_contract_exports():
    assert IManagedHttpClient.__abstractmethods__ >= {"close", "aclose"}
    assert IHttpRetryPolicy.__abstractmethods__ == {
        "should_retry",
        "delay_seconds",
    }
