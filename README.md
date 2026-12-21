# GPT2 Architecture
From scratch, PyTorch implementation of the GPT architecture with manual mechanisms &amp; technical documentation

Currently, byte-pair encoding is scaffolded before turning into a full-on tokenizer, the plan is to also
optimize it algorithmically and reduce performance overhead. 

The byte-pair encoding is separate from the architecture itself, wherein the components of GPT would
rely on PyTorch manual classes and methods rather than the abstract classes provided by PyTorch. 

While NumPy or C++ implementation strips almost all of the abstraction, implementing it on PyTorch enables understanding each components and
build a mental model without obstruction from low-level math operation optimizations. 
