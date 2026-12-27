from swarmauri_tool_getclassinfo import GetClassInfoTool

source = """class Store:
    class Item:
        @property
        def price(self) -> int:
            return 10

item = Store.Item()
"""
result = GetClassInfoTool().call(source, "Store.Item")
if "error" in result:
    print(result["error"])
else:
    print(result["methods"][0]["decorators"])
    print(result["references"])
