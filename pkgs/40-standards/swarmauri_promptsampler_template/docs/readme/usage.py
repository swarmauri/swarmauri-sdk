from swarmauri_promptsampler_template import PromptTemplateSampler

sampler = PromptTemplateSampler(templates=["Explain {topic}"], seed=42)
assert sampler.sample_many(2, replace=True, variables={"topic": "tides"}) == [
    "Explain tides",
    "Explain tides",
]
