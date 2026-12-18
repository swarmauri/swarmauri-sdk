import ast

CASES = {
    "coverage:pair": ("x,y=1,2", ["x", "y"]),
    "coverage:nested": ("[x,(y,z)]=[1,(2,3)]", ["x", "y", "z"]),
    "coverage:star": ("x,*tail=[1,2,3]", ["x", "tail"]),
    "coverage:chain": ("x,y=pair=(1,2)", ["x", "y", "pair"]),
    "correctness:deleted": ("x=1\ndel x", []),
    "correctness:multi-delete": ("x=1\ny=2\ndel x,y", []),
    "correctness:tuple-delete": ("x=1\ny=2\ndel (x,y)", []),
    "correctness:rebinding": ("x=1\ndel x\nx=2", ["x"]),
    "consistency:annotation": ("x:int\ny:str='yes'", ["y"]),
    "consistency:imports": (
        "import math as m\nfrom math import sin as s",
        ["m", "s"],
    ),
    "conformance:scope": (
        "class C: pass\ndef f():\n    hidden=1\nasync def g(): pass",
        ["C", "f", "g"],
    ),
    "conformance:attribute": ("class C: pass\nC.x=1\ndel C.x", ["C"]),
    "conformance:subscript": (
        "xs=[1,2]\ni=0\nxs[i]=3\ndel xs[i]",
        ["xs", "i"],
    ),
    "conformance:rvalue": ("x=len('a')", ["x"]),
}


def checks(discover):
    """Parse fixtures without executing source or reading a checkout."""
    return {
        label: set(discover(ast.parse(code))) == set(expected)
        for label, (code, expected) in CASES.items()
    }
