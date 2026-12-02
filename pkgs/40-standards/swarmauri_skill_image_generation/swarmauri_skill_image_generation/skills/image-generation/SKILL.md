---
name: image-generation
description: Generate images from text prompts.
allowed-tools: GenerateImageTool
metadata:
  triggers: "generate, generation, create, draw, render, illustrate, make an image, image-generation"
---
Turn the user's request into a clear image prompt and call GenerateImageTool. Use its returned artifact IDs to reference the images. If the toolkit returns signed results, report the recorded signature IDs. If signing failed, report the failure without claiming the images are available.
