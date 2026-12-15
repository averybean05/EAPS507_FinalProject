
import sys
from pathlib import Path

import numpy as np
import xarray as xr

sys.path.insert(
    0, str(Path(__file__).resolve().parents[1] / "src")
)

from analysis_tools import (
    summarize_depth,
    exclude_depth,
    mask_sparse_cells
)


# Normal test
def test_summarize_depth():
    result = summarize_depth([5, 10, 15])
    assert result == (5, 15, 10)


# Error test
def test_empty_depth():
    try:
        summarize_depth([])
    except ValueError:
        return

    raise AssertionError("Expected ValueError")


# Test removal of selected earthquake depths
def test_exclude_depth():
    dataset = xr.Dataset(
        {"depth": ("event", [5, 10, 20])}
    )

    result = exclude_depth(dataset, 10)

    np.testing.assert_array_equal(
        result.depth.values, [5, 20]
    )


# Vectorized test
def test_mask_sparse_cells():
    values = xr.DataArray([10, 20, 30])
    counts = xr.DataArray([2, 5, 8])

    result = mask_sparse_cells(values, counts, 5)

    np.testing.assert_allclose(
        result.values,
        [np.nan, 20, 30],
        equal_nan=True
    )


if __name__ == "__main__":
    test_summarize_depth()
    test_empty_depth()
    test_exclude_depth()
    test_mask_sparse_cells()

    print("All four tests passed.")
