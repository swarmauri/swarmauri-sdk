import pytest
from swarmauri_evaluator_syntactic_compression import (
    SyntacticCompressionEvaluator,
)


@pytest.mark.unit
def test_boundaries():
    ev = SyntacticCompressionEvaluator()
    s = ev.evaluate(
        4,
        articles=[0],
        copulas=[2],
        other=[3],
        protected=[1],
        before=4,
        equivalent=True,
    )
    assert (s.articles, s.copulas, s.function_words, s.efficiency) == (
        0.25,
        0.25,
        0.75,
        0.25,
    )
    for kw in [
        dict(articles=[0], protected=[0]),
        dict(articles=[0], copulas=[0]),
    ]:
        with pytest.raises(ValueError):
            ev.evaluate(2, before=2, equivalent=True, **kw)
