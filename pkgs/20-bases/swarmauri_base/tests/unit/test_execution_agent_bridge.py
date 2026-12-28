"""Shared entry points should work without the default execution agent."""

import asyncio

import pytest

from swarmauri_base.agents.ExecutionAgentBase import ExecutionAgentBase


class AlternateAgent(ExecutionAgentBase):
    def submit(self, objective):
        return f"task-{objective}"

    async def run(self, task_id, *, max_steps=32):
        return task_id, max_steps

    async def advance(self, task_id):
        raise AssertionError

    def pause(self, task_id):
        raise AssertionError

    def resume(self, task_id):
        raise AssertionError

    def stop(self, task_id):
        raise AssertionError


@pytest.mark.unit
def test_subclass_inherits_both_entry_points():
    agent = AlternateAgent()
    assert agent.exec("sync") == ("task-sync", 32)
    assert agent.exec(input_data="new") == ("task-new", 32)
    assert agent.exec(input_str="old") == ("task-old", 32)
    with pytest.raises(TypeError, match="input_data"):
        agent.exec(input_data="new", input_str="old")
    assert asyncio.run(agent.aexec("async")) == ("task-async", 32)
    with pytest.raises(ValueError, match="decision provider"):
        agent.exec("bad", {"model": "unexpected"})
    with pytest.raises(ValueError, match="decision provider"):
        asyncio.run(agent.aexec("bad", {"model": "unexpected"}))
