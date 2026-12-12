import swarmauri_rust_tokenizer

# Load the text from a file
text = swarmauri_rust_tokenizer.load_text("example.txt")

# Tokenize the text
tokens = swarmauri_rust_tokenizer.tokenize(text)

# Get the regex pattern used for tokenization
pattern = swarmauri_rust_tokenizer.get_pattern()

# Save the text to a file
swarmauri_rust_tokenizer.save_text("output.txt", text)

# Read the text from a file
read_text = swarmauri_rust_tokenizer.read_text("example.txt")

# Tokenize the text again
tokens = swarmauri_rust_tokenizer.tokenize(read_text)

# Get the normalized text
normalized_text = swarmauri_rust_tokenizer.normalize_unicode(read_text)

# Print the results
print("Tokens:", tokens)
print("Normalized Text:", normalized_text)
