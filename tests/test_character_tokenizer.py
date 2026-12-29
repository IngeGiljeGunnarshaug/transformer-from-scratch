import pytest

from transformer_from_scratch.tokenization.character import CharacterTokenizer


@pytest.mark.parametrize(
    "corpus, size",
    [("banana", 3), ("abcte", 5), ("aaabbbcccfys", 6), (" ", 1)],
)
def test_number_unique_characters(corpus, size):
    tokenizer_a = CharacterTokenizer(corpus)

    assert tokenizer_a.vocab_size == size


@pytest.mark.parametrize(
    "corpus, encode, ids",
    [
        ("banana", "abn", [i for i in range(len(set("banana")))]),
        ("abcre", "abcer", [i for i in range(len(set("abcre")))]),
        ("aaabbbccctest", "abcest", [i for i in range(len(set("aaabbbccctest")))]),
    ],
)
def test_contiguous_token_ids(corpus, encode, ids):
    tokenizer = CharacterTokenizer(corpus)

    assert tokenizer.encode(encode) == ids


@pytest.mark.parametrize(
    "corpus, text, expected_encodings",
    [("banana", "ba", [1, 0]), ("abcre", "re", [4, 3])],
)
def test_encoding(corpus, text, expected_encodings):
    tokenizer = CharacterTokenizer(corpus)
    encoding = tokenizer.encode(text)

    assert encoding == expected_encodings


@pytest.mark.parametrize(
    "corpus, text, expected_decodings",
    [("banana", [1, 0], "ba"), ("abcre", [4, 3], "re")],
)
def test_decoding(corpus, text, expected_decodings):
    tokenizer = CharacterTokenizer(corpus)
    decoding = tokenizer.decode(text)

    assert decoding == expected_decodings


@pytest.mark.parametrize(
    "corpus, text",
    [
        ("banana", "ba"),
        ("abcre", "re"),
        (" æøå", "æ ø å"),
        ("æøå", "æøå"),
        ("hello world", "hello world"),
        ("   ", "   "),
        ("ÆØÅæøå", "ÆØÅæøå"),
    ],
)
def test_roundtrip(corpus, text):
    tokenizer = CharacterTokenizer(corpus)

    assert tokenizer.decode(tokenizer.encode(text)) == text


@pytest.mark.parametrize(
    "corpus_1, corpus_2, text", [("banana", "nab", "ban"), ("test", "ste", "set")]
)
def test_deterministic_tokenizer(corpus_1, corpus_2, text):
    tokenizer_1 = CharacterTokenizer(corpus_1)
    tokenizer_2 = CharacterTokenizer(corpus_2)

    assert tokenizer_1.encode(text) == tokenizer_2.encode(text)


@pytest.mark.parametrize(
    "corpus, text, expected_encoding",
    [
        ("abcabc", "aaaa", [0, 0, 0, 0]),
        ("testtesttt", "tteesstt", [2, 2, 0, 0, 1, 1, 2, 2]),
    ],
)
def test_repeating_characters(corpus, text, expected_encoding):
    tokenizer = CharacterTokenizer(corpus)

    assert tokenizer.encode(text) == expected_encoding


@pytest.mark.parametrize(
    "corpus, text, expected_encoding",
    [
        ("abc test \n", "b a \n", [3, 1, 2, 1, 0]),
        (
            """efg hij \t
         """,
            " e \t f",
            [2, 3, 2, 0, 2, 4],
        ),
    ],
)
def test_whitespaces_tabs_newline(corpus, text, expected_encoding):
    tokenizer = CharacterTokenizer(corpus)

    assert tokenizer.encode(text) == expected_encoding


@pytest.mark.parametrize(
    "corpus, text, expected_encoding",
    [("aæbøcå", "æøå", [4, 5, 3]), ("påøæ", "åæø", [1, 2, 3])],
)
def test_unicode_support(corpus, text, expected_encoding):
    tokenizer = CharacterTokenizer(corpus)

    assert tokenizer.encode(text) == expected_encoding


def test_empty_encode():
    tokenizer = CharacterTokenizer("abc")

    assert tokenizer.encode("") == []


def test_empty_decode():
    tokenizer = CharacterTokenizer("abc")

    assert tokenizer.decode([]) == ""


def test_unknown_character():
    tokenizer = CharacterTokenizer("abc")

    with pytest.raises(ValueError):
        tokenizer.encode("d")


def test_upper_boundary_token_id():
    tokenizer = CharacterTokenizer("abc")

    with pytest.raises(ValueError):
        tokenizer.decode([tokenizer.vocab_size])


def test_negative_token_id():
    tokenizer = CharacterTokenizer("abc")
    with pytest.raises(ValueError):
        tokenizer.decode([-5])


def test_boolean_token_id():
    tokenizer = CharacterTokenizer("abc")
    with pytest.raises(TypeError):
        tokenizer.decode([True])


def test_string_token_id():
    tokenizer = CharacterTokenizer(" ")
    with pytest.raises(TypeError):
        tokenizer.decode(["abc"])


def test_empty_corpus():
    with pytest.raises(ValueError):
        CharacterTokenizer("")


@pytest.mark.parametrize("corpus", [([1]), (5), (True)])
def test_non_string_corpus(corpus):
    with pytest.raises(TypeError):
        CharacterTokenizer(corpus)


@pytest.mark.parametrize("token_ids", ["abc", True, 123, None])
def test_non_list_decoding_input(token_ids):
    tokenizer = CharacterTokenizer("abc")

    with pytest.raises(TypeError):
        tokenizer.decode(token_ids)


@pytest.mark.parametrize("text", [123, True, None, ["a", "b"]])
def test_non_string_encoding_input(text):
    tokenizer = CharacterTokenizer("abc")

    with pytest.raises(TypeError):
        tokenizer.encode(text)
