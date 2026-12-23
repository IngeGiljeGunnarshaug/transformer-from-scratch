import random

import torch


def set_seed(seed: int) -> None:
    """Set a seed and configure the same seed for Python and PyTorch RNGs.

    Reset the global RNG state of Python and PyTorch.
    Reapplying the same seed allows each RNG to reproduce its sequence.
    Does not ensure that following calculations are deterministic.
    Args:
        seed: Int in range [-2**63, 2**64 - 1].
    Raises:
        TypeError: seed is not an integer.
        ValueError: seed is outside allowed range [-2**63, 2**64 - 1].
    """
    if type(seed) is not int:
        raise TypeError("Seed must be an integer.")

    if not -(2**63) <= seed <= 2**64 - 1:
        raise ValueError("Seed must be in the range [-2**63, 2**64 - 1]")

    random.seed(seed)
    torch.manual_seed(seed)
