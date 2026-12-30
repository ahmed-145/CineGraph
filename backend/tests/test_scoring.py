from math import hypot

import pytest

from scoring import intersection_score, three_axis_vector


@pytest.mark.parametrize("axis", range(3))
def test_each_axis_contributes_to_cosine(axis):
    axes = [[1., 0.], [0., 1.], [-1., 0.]]
    seed = three_axis_vector(*axes)
    assert seed == [1., 0., 0., 1., -1., 0.]
    axes[axis] = [0., 0.]
    candidate = three_axis_vector(*axes)
    # Reference cosine for the vector sent to Qdrant.
    cosine = sum(a * b for a, b in zip(seed, candidate)) / (hypot(*seed) * hypot(*candidate))
    assert cosine == pytest.approx((2 / 3) ** 0.5)


@pytest.mark.parametrize("weights,scores,expected", [
    ({}, {1: .8, 2: .4}, .6),
    ({1: 3}, {1: .8, 2: .4}, .7),
    ({2: 3}, {1: .8}, .2),
    ({1: 0, 2: 0}, {1: .8, 2: .4}, 0),
])
def test_intersection(weights, scores, expected):
    assert intersection_score([1, 2], weights, scores) == pytest.approx(expected)
