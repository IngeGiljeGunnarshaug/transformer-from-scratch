import random

import pytest
import torch

from transformer_from_scratch.reproducibility import set_seed


def test_python_rng_same_seed():
    seed = 10
    set_seed(seed)
    first_sequence = [random.random() for _ in range(5)]

    set_seed(seed)
    second_sequence = [random.random() for _ in range(5)]

    assert first_sequence == second_sequence


def test_python_rng_different_seed():
    first_seed = 10
    set_seed(first_seed)
    first_sequence = [random.random() for _ in range(5)]

    second_seed = 20
    set_seed(second_seed)
    second_sequence = [random.random() for _ in range(5)]

    assert first_sequence != second_sequence


def test_pytorch_rng_same_seed():
    seed = 20
    set_seed(seed)
    first_sequence = torch.rand(5, device="cpu")

    set_seed(seed)
    second_sequence = torch.rand(5, device="cpu")

    assert torch.equal(first_sequence, second_sequence)


def test_pytorch_rng_different_seed():
    first_seed = 10
    set_seed(first_seed)
    first_sequence = torch.rand(5, device="cpu")

    second_seed = 20
    set_seed(second_seed)
    second_sequence = torch.rand(5, device="cpu")

    assert not torch.equal(first_sequence, second_sequence)


@pytest.mark.parametrize("seed", [2.2, "9.53", None, True, False])
def test_set_seed_rejects_non_integer(seed):
    with pytest.raises(TypeError):
        set_seed(seed)


@pytest.mark.parametrize("seed", [-(2**63) - 1, 2**64])
def test_set_seed_rejects_invalid_range(seed):
    with pytest.raises(ValueError):
        set_seed(seed)


@pytest.mark.parametrize("seed", [-(2**63), 0, 2**64 - 1])
def test_set_seed_accepts_valid_boundaries(seed):
    set_seed(seed)


@pytest.fixture(autouse=True)
def preserve_rng_state():
    python_state = random.getstate()
    pytorch_state = torch.get_rng_state()

    yield

    random.setstate(python_state)
    torch.set_rng_state(pytorch_state)
