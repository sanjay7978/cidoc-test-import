from textstats import mean_length, word_counts


def test_word_counts_ignores_case():
    assert word_counts(["Hi", "hi", "yo"]) == {"hi": 2, "yo": 1}


def test_mean_length():
    assert mean_length(["ab", "abcd"]) == 3.0
    assert mean_length([]) == 0.0
