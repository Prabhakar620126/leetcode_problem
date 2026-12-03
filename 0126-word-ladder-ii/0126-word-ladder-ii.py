import string
from collections import defaultdict


class Solution:
    def findLadders(
        self, beginWord: str, endWord: str, wordList: list[str]
    ) -> list[list[str]]:
        wordList = set(wordList)

        if endWord not in wordList:
            return []

        parents = defaultdict(list)
        curr_level = {beginWord}
        found = False

        while curr_level and not found:
            wordList -= curr_level
            next_level = set()

            for word in curr_level:
                for i in range(len(word)):
                    for char in string.ascii_lowercase:
                        if char == word[i]:
                            continue

                        new_word = word[:i] + char + word[i + 1 :]
                        if new_word in wordList:
                            if new_word == endWord:
                                found = True
                            next_level.add(new_word)
                            parents[new_word].append(word)

            curr_level = next_level

        result = []
        path = [endWord]

        def backtrack(word: str) -> None:
            if word == beginWord:
                result.append(path[::-1])
                return

            for parent in parents[word]:
                path.append(parent)
                backtrack(parent)
                path.pop()

        backtrack(endWord)
        return result