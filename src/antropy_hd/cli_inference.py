# Copyright (c) 2026 Daniel Ari Friedman
"""Explicit whole-observation file comparisons with byte-bound resampling configuration."""

from __future__ import annotations

import hashlib
from io import BytesIO
from pathlib import Path

import numpy as np
from numpy.typing import NDArray
from pydantic import JsonValue

from antropy_hd.errors import ParameterError
from antropy_hd.inference import permutation_test
from antropy_hd.inference_models import PermutationConfig
from antropy_hd.validation import as_real_array


def _observations_and_digest(path: Path) -> tuple[NDArray[np.float64], str]:
    suffix = path.suffix.lower()
    if suffix not in {".npy", ".csv"}:
        raise ParameterError("input", "Inference inputs require .npy or .csv vectors")
    content = path.read_bytes()
    source = BytesIO(content)
    if suffix == ".npy":
        array = as_real_array(np.load(source, allow_pickle=False))
    else:
        array = as_real_array(np.loadtxt(source, delimiter=",", ndmin=1))
    if array.ndim != 1:
        raise ParameterError("input", "Inference requires one value per independent observation")
    return array, hashlib.sha256(content).hexdigest()


def load_observations(path: Path) -> NDArray[np.float64]:
    """Accept only an explicit vector, never treating grid cells as inferred replicates."""
    return _observations_and_digest(path)[0]


def compare_files(first: Path, second: Path, config_path: Path) -> dict[str, JsonValue]:
    """Bind both actual input files and the exact consumed immutable test configuration."""
    config_bytes = config_path.read_bytes()
    config = PermutationConfig.model_validate_json(config_bytes)
    first_values, first_digest = _observations_and_digest(first)
    second_values, second_digest = _observations_and_digest(second)
    result = permutation_test(first_values, second_values, config=config)
    return {
        "test": result.model_dump(mode="json"),
        "first_file_sha256": first_digest,
        "second_file_sha256": second_digest,
        "config_file_sha256": hashlib.sha256(config_bytes).hexdigest(),
    }
