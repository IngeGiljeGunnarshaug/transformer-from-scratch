class CharacterTokenizer:
    """Deterministic, lossless character-level tokenizer.
    Token IDs are assigned in ascending Unicode order.
    The vocabulary remains fixed after initialization.
    """

    def __init__(self, corpus: str) -> None:
        """Initialize the tokenizer from a training corpus.
        Args:
            corpus: Non-empty string used to construct the vocabulary.
        Raises:
            TypeError: If corpus is not a string.
            ValueError: If corpus is an empty string.
        """
        if not isinstance(corpus, str):
            raise TypeError("Corpus must be a string.")
        if corpus == "":
            raise ValueError("Corpus must contain characters.")

        # Derive both mappings from the same ordered vocabulary.
        self._id_to_char = tuple(sorted(set(corpus)))
        self._char_to_id = {char: index for index, char in enumerate(self._id_to_char)}

    @property
    def vocab_size(self) -> int:
        """Return the number of unique characters in the vocabulary."""
        return len(self._id_to_char)

    def encode(self, text: str) -> list[int]:
        """Encode text into character-level token IDs.
        Args:
            text: Text only containing characters in the vocabulary.
        Returns:
            A list of token IDs. Empty text returns empty list.
        Raises:
            TypeError: If text is not a string.
            ValueError: If text contains a character not in the vocabulary.
        """
        if not isinstance(text, str):
            raise TypeError("Text must be a string.")
        for pos, c in enumerate(text):
            if c not in self._char_to_id:
                raise ValueError(
                    f"{c!r} at position {pos} is an unsupported character."
                )
        return [self._char_to_id[c] for c in text]

    def decode(self, token_ids: list[int]) -> str:
        """Decode character-level token IDs to text.
        Args:
            token_ids: List containing token IDs in range [0, vocabulary size - 1].
        Returns:
            A string with characters from token IDs joined together.
                Empty list returns empty string.
        Raises:
            TypeError: If token_ids is not a list, or contains values
                that are not integers.
            ValueError: If a token ID is outside allowed range.
        """
        if not isinstance(token_ids, list):
            raise TypeError("Token IDs must be a list.")
        for pos, i in enumerate(token_ids):
            # Use exact type checking to reject booleans.
            if type(i) is not int:
                raise TypeError(f"{i!r} at {pos} must be an integer.")
            if not 0 <= i < self.vocab_size:
                raise ValueError(
                    f"{i!r} at {pos} is outside valid range [0, {self.vocab_size - 1}]."
                )
        tokens = [self._id_to_char[i] for i in token_ids]
        text = "".join(tokens)

        return text
