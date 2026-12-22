# group-anagrams

Grouping a list of strings into anagram groups, built entirely
from scratch via a canonical-form dictionary key.

## Decisions worth knowing

- **Sorting each word's characters produces a canonical key that
  is identical for every anagram of that word and different for
  any non-anagram** - two strings are anagrams exactly when one is
  a rearrangement of the other's characters, and sorting removes
  exactly the ordering information that distinguishes
  rearrangements while preserving everything that distinguishes
  different character multisets.
- **A single dictionary pass (O(n · k log k), n words of average
  length k) replaces pairwise comparison (O(n² · k))** - each word
  is canonicalized once and bucketed by that key, rather than
  being compared against every word already placed into a group.
- **Groups and words within a group preserve input order**
  (`dict` and `defaultdict` both maintain insertion order in
  Python), so the result is deterministic for a given input order,
  even though the grouping itself is order-independent.

## Usage

```python
from group_anagrams import group_anagrams

group_anagrams(["eat", "tea", "tan", "ate", "nat", "bat"])
# [["eat", "tea", "ate"], ["tan", "nat"], ["bat"]]
```

## Tests

`pytest` (6 tests) plus an end-to-end demo: a word-game tile-rack
anagram-grouping scenario, degenerate cases, and 100 random word
lists matched against an independent `Counter`-comparison
reference.

- `test_many_random_word_lists_match_a_counter_comparison_reference`
  is the strongest available correctness check - confirming the
  sorted-characters key construction captures exactly the "same
  multiset of characters" relation, across many random word lists.
- One of this project's own tests initially had a mistaken
  expected value (the groups' relative order in the assertion did
  not match actual sort order) - caught immediately when the test
  itself failed, and fixed by correcting the expected order.

## Known limitations

- Words are compared as exact character sequences; this treats
  case-sensitively (`"Eat"` and `"tea"` are not considered
  anagrams of each other) and does not normalize Unicode forms,
  whitespace, or punctuation.
- The sorted-characters key is simple and correct but not the most
  efficient possible for very long strings restricted to a small
  alphabet; a character-count-based key would be O(k) instead of
  O(k log k) per word in that special case, but was not needed for
  the general string inputs this function supports.
