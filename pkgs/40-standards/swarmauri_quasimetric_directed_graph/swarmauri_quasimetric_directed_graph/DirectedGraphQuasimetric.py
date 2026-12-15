from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.quasimetrics.QuasimetricBase import QuasimetricBase
from pydantic import Field, field_validator
from typing import Annotated
from heapq import heappop, heappush


@ComponentBase.register_type(QuasimetricBase, "DirectedGraphQuasimetric")
class DirectedGraphQuasimetric(QuasimetricBase):
    """Find shortest paths on strongly connected directed graphs with
    positive edge costs."""

    type: Literal["DirectedGraphQuasimetric"] = "DirectedGraphQuasimetric"

    edges: tuple[
        tuple[str, str, Annotated[float, Field(gt=0, allow_inf_nan=False)]],
        ...,
    ]

    @field_validator("edges")
    @classmethod
    def connected(cls, edges):
        if not edges:
            raise ValueError("Expected edges")
        for reverse in (False, True):
            graph = {}
            for u, v, _ in edges:
                if reverse:
                    u, v = v, u
                graph.setdefault(u, []).append(v)
                graph.setdefault(v, [])
            seen = set()
            stack = [edges[0][0]]
            while stack:
                node = stack.pop()
                if node not in seen:
                    seen.add(node)
                    stack.extend(graph[node])
            if len(seen) != len(graph):
                raise ValueError("Expected a strongly connected graph")
        return edges

    def distance(self, x, y):
        graph = {}
        for u, v, w in self.edges:
            graph.setdefault(u, []).append((v, w))
        if x not in graph or y not in graph:
            raise ValueError("Unknown vertex")
        queue = [(0.0, x)]
        seen = set()
        while queue:
            cost, node = heappop(queue)
            if node == y:
                return cost
            if node in seen:
                continue
            seen.add(node)
            for v, w in graph[node]:
                if v not in seen:
                    heappush(queue, (cost + w, v))
        raise ValueError("No path")
