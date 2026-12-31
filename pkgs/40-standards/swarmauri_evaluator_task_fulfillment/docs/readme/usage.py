from swarmauri_evaluator_task_fulfillment import TaskFulfillmentEvaluator

provider = TaskFulfillmentEvaluator()
print(provider.evaluate({"edited": True}, required=["edited"]))
