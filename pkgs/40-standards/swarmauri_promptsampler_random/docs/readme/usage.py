from swarmauri_promptsampler_random import RandomPromptSampler

sampler = RandomPromptSampler(prompts=["Summarize", "Explain"], seed=42)
assert sorted(sampler.sample_many(2)) == ["Explain", "Summarize"]
