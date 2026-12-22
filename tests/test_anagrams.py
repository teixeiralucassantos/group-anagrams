import random
from collections import Counter

from group_anagrams import group_anagrams


def _brute_force_group(words):
    groups = []
    for word in words:
        word_counts = Counter(word)
        for group in groups:
            if Counter(group[0]) == word_counts:
                group.append(word)
                break
        else:
            groups.append([word])
    return groups


def _as_sorted_sets(groups):
    return sorted(sorted(group) for group in groups)


class TestGroupAnagrams:
    def test_a_classic_mixed_list(self):
        words = ["eat", "tea", "tan", "ate", "nat", "bat"]
        result = group_anagrams(words)
        assert _as_sorted_sets(result) == [["ate", "eat", "tea"], ["bat"], ["nat", "tan"]]

    def test_an_empty_list(self):
        assert group_anagrams([]) == []

    def test_a_single_empty_string(self):
        assert group_anagrams([""]) == [[""]]

    def test_every_word_preserved_exactly_once(self):
        words = ["abc", "cba", "bac", "xyz"]
        result = group_anagrams(words)
        assert sum(len(group) for group in result) == len(words)

    def test_words_with_no_anagram_partner_form_singleton_groups(self):
        words = ["abc", "def", "ghi"]
        result = group_anagrams(words)
        assert len(result) == 3
        assert all(len(group) == 1 for group in result)


class TestRandomStressAgainstBruteForce:
    def test_many_random_word_lists_match_a_counter_comparison_reference(self):
        """The core correctness property: the sorted-characters
        canonical key must group words identically to an
        independent reference that directly compares each word's
        character Counter against every existing group's
        representative - confirming the key construction captures
        exactly the "same multiset of characters" relation."""
        rng = random.Random(1)
        for _ in range(100):
            n = rng.randint(0, 15)
            words = ["".join(rng.choices("abc", k=rng.randint(0, 4))) for _ in range(n)]
            assert _as_sorted_sets(group_anagrams(words)) == _as_sorted_sets(
                _brute_force_group(words)
            )
