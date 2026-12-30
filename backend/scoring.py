"""Vector layout for Qdrant cosine search and cross-seed score fusion."""


def three_axis_vector(text: list, vibe: list, visual: list) -> list:
    return text + vibe + visual


def intersection_score(seed_ids: list[int], weights: dict[int, float],
                       scores: dict[int, float]) -> float:
    """A missing match contributes zero, but its weight still counts."""
    total = sum(weights.get(sid, 1.0) for sid in seed_ids)
    weighted = sum(weights.get(sid, 1.0) * scores.get(sid, 0.0) for sid in seed_ids)
    return weighted / max(total, 1e-9)
