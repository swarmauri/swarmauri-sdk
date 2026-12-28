from swarmauri_workflowrecords_default import (
    NodeDefinition,
    EdgeDefinition,
    GraphDefinition,
    ServiceBinding,
)

item = NodeDefinition("start", "docs")
service = ServiceBinding("docs", "alice", "review", "local://docs")
finish = NodeDefinition("finish", service.service)
edge = EdgeDefinition("review", item.node_id, finish.node_id)
graph = GraphDefinition("flow", "v1", (item, finish), (edge,))
assert GraphDefinition(**graph.to_payload()).edge("review") == edge
