from swarmauri_promptsampler_template import PromptTemplateSampler

sampler = PromptTemplateSampler(templates=["Explain {topic}"], seed=42)
assert sampler.sample(variables={"topic": "orbits"}) == "Explain orbits"
