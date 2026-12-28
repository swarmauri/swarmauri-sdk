from inspect import signature

from swarmauri_taskstrategy_roundrobin import RoundRobinStrategy

print(signature(RoundRobinStrategy.assign_task))
