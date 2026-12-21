# DOCUMENTATION
This file serves as technical documentation of the architecture and not for the code itself, apart from implementation details.

## Tokenizing
At the core of natural language processing, ingesting text input is not without a method to perform the ingestion,
this is called tokenization - which is a form of encoding or turning inputs into another type of input that can
be processed. Tokenizing meant that characters and words are compressed into a data model that does not
reduce the information of the texts. A data model is a structure that is applied per data, hence "data model"

### Tokenizing: Byte-level BPE
The tokenizing mechanism applied in the GPT-2 architecture is the Byte-level Byte-pair Encoding. In this implementation,
dictionaries are utilized to store the characters that are seen in the text to create a data model. Such that, the 
frequencies will serve as a basis for encountering any future letters per word processed. The implementation of the tokenizer
loops on pre-processed strings, totalling 3 loops across the logic: 1 loop as a single pass over the cleaned text and 2 loops, 1 nested
to perform nested-logic on to the single-pass looped cleaned text.
