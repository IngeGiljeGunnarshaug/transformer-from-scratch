# Architecture

This document defines the architecture for this project, including responsibilities and distinction between implemented and planned.

## 1. Decoder-only Transformer Description

The decoder-only Transformer will receive token IDs as input. It will then learn relationships during training with causal self-attention, meaning that it learns the relationships between a token and its preceding tokens (including itself) in a sequence. It will then use these learned relationships to repeatedly predict and append the next token autoregressively during the inference phase. It will not contain a separate encoder.

## 2. Individual component responsibility

### I) Tokenizer

The tokenizer should split text into tokens and assign each distinct token a unique token ID using byte-pair encoding. It should be fitted on training data exclusively and learned vocabulary and merge rules should remain fixed when tokenizing validation and test data. It should also support converting token IDs back to text.

### II) Data processing

The data processing should consist of these parts:

* Dataset splitting: Split the dataset into training, validation and test data
* Tokenizer: Use tokenizer to convert dataset to token IDs
* Sequence separation: Organize the token IDs into sequences of appropriate lengths while keeping the token order
* Input-Target preparation: Create input sequences with corresponding next-token prediction targets
* Batching: Group the sequences for efficient training

### III) Model:

The model should consist of these parts:

* Embedding: Assign each unique token ID an embedding vector
* Positional encoding: Assign a vector representing the position of each token
* Multiple Transformer blocks consisting of:
    1. Masked multi-head self-attention: Incorporate contextual relationships between each token and its preceding tokens (including itself) in a sequence
    2. Add & Norm: Add the original input of the sublayer to its output and normalizes the token representations
    3. Feed-forward network: Transform each token's representation independently 
    4. Add & Norm: Add the original input of the sublayer to its output and normalizes the token representations
* Output layer: Linear projection of final representation producing vocabulary-sized logits for each token position

### IV) Training:

The training component should repeatedly complete this sequence of steps in batches of training data:

* Forward pass: Pass the processed training data through the model to obtain logits
* Loss calculation: Measure the difference between the prediction and the next token ID target using a loss function
* Backpropagation: Calculate the gradients of the loss with respect to the trainable parameters
* Optimization: Update the trainable parameters with an optimizer using only training data

Evaluate the model with validation data without updating parameters after each epoch, and final evaluation with test data after model selection.

### V) Inference:

The inference phase should consist of these steps:

* Tokenize input text to a sequence of token IDs
* Sliding context window of 128, removing the oldest token from context window when limit is exceeded
* Produce logits using trained model (parameters are not updated)
* Select and append next token to sequence, using the logits at the final position to predict the next token (repeating this and two previous step until stopping conditions are met)
* Decode sequence of token IDs to output text

## 3. Evaluation

The correctness of the software will be assessed with unit tests using pytest for individual components and to verify causal masking.

The model performance should be assessed through model quality, cross-entropy loss and perplexity computed on validation and test data, and computational performance, training and inference throughput and inference latency.

## 4. Implemented vs Planned functionality

**Planned:** Functionality is described in the architecture but not yet implemented.
**Partially implemented:** Some implementation exists, but the intended functionality is incomplete.
**Implemented:** The intended functionality exists and behaves as intended.
**Verified:** The implementation satisfies its defined acceptance criteria and passes the relevant verification procedures.

| Functionality | Status |
| --- | --- |
| Tokenizer | Planned |
| Data processing | Planned |
| Model | Planned |
| Training | Planned |
| Inference | Planned |