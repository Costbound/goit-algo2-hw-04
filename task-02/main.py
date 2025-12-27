from trie import Trie


class Homework(Trie):
    def count_words_with_suffix(self, pattern) -> int:
        if not isinstance(pattern, str) or not pattern:
            raise TypeError(
                f"Illegal argument for count_words_with_suffix: pattern = {pattern} must be a non-empty string"
            )

        all_keys = self.keys()

        count = 0
        for key in all_keys:
            if key.endswith(pattern):
                count += 1

        return count

    def has_prefix(self, prefix) -> bool:
        if not isinstance(prefix, str) or not prefix:
            raise TypeError(
                f"Illegal argument for has_prefix: prefix = {prefix} must be a non-empty string"
            )

        current = self.root
        for char in prefix:
            if char not in current.children:
                return False
            current = current.children[char]

        return current.value is not None or len(current.children) > 0


if __name__ == "__main__":
    trie = Homework()
    words = ["apple", "application", "banana", "cat", "rat"]
    for i, word in enumerate(words):
        trie.put(word, i)

    print("Testing count_words_with_suffix:")
    # Перевірка кількості слів, що закінчуються на заданий суфікс
    result = trie.count_words_with_suffix("e")
    print(f"  Words ending with 'e': {result}")
    assert result == 1  # apple

    result = trie.count_words_with_suffix("ion")
    print(f"  Words ending with 'ion': {result}")
    assert result == 1  # application

    result = trie.count_words_with_suffix("a")
    print(f"  Words ending with 'a': {result}")
    assert result == 1  # banana

    result = trie.count_words_with_suffix("at")
    print(f"  Words ending with 'at': {result}")
    assert result == 2  # cat, bat

    result = trie.count_words_with_suffix("z")
    print(f"  Words ending with 'z': {result}")
    assert result == 0  # none

    result = trie.count_words_with_suffix("ION")
    print(f"  Words ending with 'ION': {result}")
    assert result == 0  # noine (case-sensitive)

    print("\nTesting has_prefix:")
    # Перевірка наявності префікса
    result = trie.has_prefix("app")
    print(f"  Has prefix 'app': {result}")
    assert result == True  # apple, application

    result = trie.has_prefix("bat")
    print(f"  Has prefix 'bat': {result}")
    assert result == False

    result = trie.has_prefix("ban")
    print(f"  Has prefix 'ban': {result}")
    assert result == True  # banana

    result = trie.has_prefix("ca")
    print(f"  Has prefix 'ca': {result}")
    assert result == True  # cat

    print("\n✅ All tests passed!")
