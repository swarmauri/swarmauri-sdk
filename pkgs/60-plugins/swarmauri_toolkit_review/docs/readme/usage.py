from swarmauri_toolkit_review import ReviewToolkit

toolkit = ReviewToolkit()
print(
    toolkit.tools["review_work"](request={"requirements": ["proof"]})[
        "verdict"
    ]
)
