from swarmauri_tracing import SimpleTracer


def test_nested_traces_close_in_stack_order():
    tracer = SimpleTracer.instance()
    parent = tracer.start_trace("parent")
    child = tracer.start_trace("child")
    assert child.get_trace_id() != parent.get_trace_id()
    tracer.end_trace()
    assert child.end_time is not None
    assert parent.end_time is None
    tracer.end_trace()
    assert parent.end_time is not None
    assert not tracer.trace_stack
