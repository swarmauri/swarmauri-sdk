from swarmauri_tool_getclassinfo import GetClassInfoTool

source = "class Item(Record):\n    price: int"
result = GetClassInfoTool()(source, "Item")
print(result["bases"], result["attributes"][0]["name"])
