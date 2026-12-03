from collections import deque, defaultdict

class Solution:
    def findLadders(
        self, beginWord: str, endWord: str, wordList: list[str]
    ) -> list[list[str]]:
        wordSet = set(wordList)
        if endWord not in wordSet:
            return []

        wordSet.discard(beginWord)
        parents = defaultdict(list)  # child_word -> list of parent words on shortest paths
        queue = deque([beginWord])
        found = False

        # Step 1: BFS layer-by-layer (each word expanded only ONCE)
        while queue and not found:
            level_size = len(queue)
            visited_this_level = set()

            for _ in range(level_size):
                word = queue.popleft()

                for i in range(len(word)):
                    prefix, suffix = word[:i], word[i + 1:]
                    for ch in "abcdefghijklmnopqrstuvwxyz":
                        if ch == word[i]:
                            continue
                        new_word = prefix + ch + suffix

                        if new_word in wordSet:
                            if new_word == endWord:
                                found = True
                            # Enqueue new_word only once per level
                            if new_word not in visited_this_level:
                                visited_this_level.add(new_word)
                                queue.append(new_word)
                            # Always record the parent edge for all shortest paths
                            parents[new_word].append(word)

            # Remove all words discovered in this layer before moving to the next
            wordSet -= visited_this_level

        if not found:
            return []

        # Step 2: DFS backwards from endWord to beginWord using parents map
        result = []

        def dfs(curr_word: str, path: list[str]):
            if curr_word == beginWord:
                result.append(path[::-1])
                return
            for p in parents[curr_word]:
                path.append(p)
                dfs(p, path)
                path.pop()

        dfs(endWord, [endWord])
        return result