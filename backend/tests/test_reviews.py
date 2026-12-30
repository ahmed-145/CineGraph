from unittest.mock import Mock

from review_sources import ReviewSource, cascading_reviews, default_sources


def test_ingestion_priority():
    assert [source.name for source in default_sources("")] == [
        "rt_kaggle", "huggingface_rt", "stanford_imdb", "ebert", "tmdb",
    ]


def test_cascade_skips_unavailable_and_failed_sources_and_deduplicates():
    sources = [Mock(spec=ReviewSource) for _ in range(5)]
    first = "A gripping tale of obsession."
    second = "The final scene is unforgettable."
    sources[0].is_available.return_value = False
    sources[1].reviews_for.side_effect = TimeoutError
    sources[2].reviews_for.return_value = ["short", first]
    sources[3].reviews_for.return_value = [first.upper(), second]
    assert cascading_reviews(42, sources, max_total=2) == [first, second]
    sources[0].reviews_for.assert_not_called()
    for source in sources[1:4]:
        source.reviews_for.assert_called_once_with(42)
    sources[4].reviews_for.assert_not_called()


def test_last_source_used_when_others_are_empty():
    sources = [Mock(spec=ReviewSource) for _ in range(5)]
    for source in sources:
        source.reviews_for.return_value = []
    sources[-1].reviews_for.return_value = ["A beautifully paced final act."]
    assert cascading_reviews(42, sources) == ["A beautifully paced final act."]
    for source in sources:
        source.reviews_for.assert_called_once_with(42)
