from swarmauri_quasimetric_directed_graph import DirectedGraphQuasimetric

measurement = DirectedGraphQuasimetric(
    edges=[
        ("draft", "review", 2),
        ("review", "live", 3),
        ("live", "draft", 10),
    ]
)
x, y = "draft", "live"
print(measurement.distances([x], [x, y]))
