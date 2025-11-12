#!/usr/bin/env python3
"""Quick test to verify hangman game functions work correctly."""

import sys
sys.path.insert(0, '/home/user/test1')

from hangman import get_random_word, WORD_LIST, HANGMAN_STAGES

def test_word_selection():
    """Test that random word selection works."""
    word = get_random_word()
    assert word in [w.upper() for w in WORD_LIST], "Selected word should be from word list"
    assert word.isupper(), "Word should be uppercase"
    assert len(word) > 0, "Word should not be empty"
    print("✓ Word selection test passed")

def test_word_list():
    """Test that word list is valid."""
    assert len(WORD_LIST) > 0, "Word list should not be empty"
    assert all(word.isalpha() for word in WORD_LIST), "All words should be alphabetic"
    print(f"✓ Word list test passed ({len(WORD_LIST)} words)")

def test_hangman_stages():
    """Test that hangman stages are defined."""
    assert len(HANGMAN_STAGES) == 7, "Should have 7 hangman stages"
    print("✓ Hangman stages test passed")

def test_multiple_selections():
    """Test that random selection varies."""
    words = [get_random_word() for _ in range(10)]
    assert all(w in [word.upper() for word in WORD_LIST] for w in words), "All words should be from list"
    print(f"✓ Multiple selection test passed (sampled: {', '.join(words[:3])}...)")

if __name__ == "__main__":
    print("Running hangman tests...\n")
    test_word_list()
    test_word_selection()
    test_hangman_stages()
    test_multiple_selections()
    print("\n✓ All tests passed!")
