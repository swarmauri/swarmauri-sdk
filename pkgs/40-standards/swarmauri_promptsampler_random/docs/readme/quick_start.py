from swarmauri_promptsampler_random import RandomPromptSampler

sampler = RandomPromptSampler(prompts=["Summarize", "Explain"], seed=42)
assert sampler.sample() in sampler.show()
