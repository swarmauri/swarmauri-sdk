from swarmauri_distribution_mixture import MixtureDistribution
from swarmauri_distribution_bernoulli import BernoulliDistribution as B

print(
    MixtureDistribution(
        distributions=[B(p=0), B(p=1)], weights=[0.75, 0.25]
    ).probability(1)
)
