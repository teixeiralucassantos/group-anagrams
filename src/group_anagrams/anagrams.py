"""Grouping a list of strings into anagram groups, built from
scratch: two strings are anagrams exactly when they have the same
multiset of characters, so sorting each string's characters
produces identical keys for every member of an anagram group and
distinct keys across different groups - letting a single
dictionary pass replace what would otherwise require comparing
every pair of strings."""

from __future__ import annotations

from collections import defaultdict

__all__ = ["group_anagrams"]


def _canonical_key(word: str) -> str:
    """Returns a canonical form of `word` that is identical for
    every anagram of `word` and different for any non-anagram.

    Sorting the characters is the simplest construction with this
    property: two strings are anagrams exactly when rearranging
    one's characters produces the other, and sorting removes
    exactly the ordering information that distinguishes
    rearrangements of the same multiset from each other, while
    preserving everything that distinguishes different multisets.
    """
    return "".join(sorted(word))


def group_anagrams(words: list[str]) -> list[list[str]]:
    """Returns the words in `words` grouped into lists, each list
    containing exactly the words that are anagrams of one another.

    A single pass computes each word's canonical key and appends it
    to that key's bucket in a dict - this is O(n * k log k) total
    (n words, average length k) rather than the O(n^2 * k) a
    pairwise-comparison approach would cost, since each word is
    canonicalized once rather than compared against every other
    word already grouped. The groups are returned in the order
    their first member was encountered, and words within a group
    keep their relative input order, so the result is deterministic
    for a given input order.
    """
    groups: dict[str, list[str]] = defaultdict(list)
    for word in words:
        groups[_canonical_key(word)].append(word)
    return list(groups.values())
