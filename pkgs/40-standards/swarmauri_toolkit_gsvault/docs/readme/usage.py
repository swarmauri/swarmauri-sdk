from swarmauri_toolkit_gsvault import GSvaultToolkit

assert len(GSvaultToolkit.compose(requests={})) == 0

assert GSvaultToolkit().tools == {}
