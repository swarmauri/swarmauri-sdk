from swarmauri_promptsampler_default import PromptSampler

sampler = PromptSampler(prompts=["Summarize", "Explain"])
assert sampler.sample() == "Summarize"
