from inspect import signature

from swarmauri_chunker_fixedlength import FixedLengthChunker

print(signature(FixedLengthChunker.chunk_text))
