"""Publish a scoped invocation event and await publisher acknowledgement."""

from .EventInvoker import EventInvoker, InvocationEvent

__version__ = "0.1.1"
__all__ = ["EventInvoker", "InvocationEvent"]
