
import numpy as np


def summarize_depth(depth):
    """Calculate the minimum, maximum, and mean earthquake depth."""
    depth = np.asarray(depth)

    if depth.size == 0:
        raise ValueError("Depth array cannot be empty.")

    return depth.min(), depth.max(), depth.mean()


def exclude_depth(dataset, depth_value=10):
    """Remove events with a specified recorded depth."""
    return dataset.where(
        dataset.depth != depth_value, drop=True
    )


def mask_sparse_cells(values, counts, min_count=5):
    """Mask geographic cells with too few earthquakes."""
    if min_count < 1:
        raise ValueError("Minimum count must be positive.")

    return values.where(counts >= min_count)
