"""Evaluators runtime errors."""


class EvaluationError(Exception):
    """
    Exception raised when an evaluator encounters an error during evaluation.

    This exception should be raised when an evaluator fails to properly
    evaluate
    a program due to issues such as invalid program structure, execution
    errors,
    or other exceptional conditions.
    """
