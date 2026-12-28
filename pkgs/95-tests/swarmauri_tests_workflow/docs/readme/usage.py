def test_local_issuer(workflow_tokens):
    service, kid, issuer = workflow_tokens
    assert service and kid
    assert issuer == "https://reference.local"
