from swarmauri_pseudometric_kernel import KernelPseudometric

measurement = KernelPseudometric(kernel=lambda x, y: x * x * y * y)
x, y = -2, 2
print(measurement.evaluate_many([x], [x, y]))
