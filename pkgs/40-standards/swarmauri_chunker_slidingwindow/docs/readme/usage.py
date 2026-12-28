from inspect import signature

from swarmauri_chunker_slidingwindow import SlidingWindowChunker

print(signature(SlidingWindowChunker.chunk_text))
