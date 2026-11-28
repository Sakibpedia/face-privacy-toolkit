import numpy as np

from face_privacy_toolkit.privacy import add_noise, pseudonymize

def test_noise_seed_is_reproducible():
    x = np.zeros(4)
    np.testing.assert_array_equal(add_noise(x, seed=7), add_noise(x, seed=7))

def test_bad_epsilon():
    import pytest
    with pytest.raises(ValueError):
        add_noise(np.zeros(2), epsilon=0)

def test_pseudonymize_is_keyed():
    assert pseudonymize("alice", b"k1") != pseudonymize("alice", b"k2")
