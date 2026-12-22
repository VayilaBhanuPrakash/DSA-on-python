class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: list[str]) -> int:
        words = set(wordList)

        queue = deque([beginWord])
        if beginWord in words:
            words.remove(beginWord)
        count = 1
        while queue:
            
            size = len(queue)
            for i in range(size):
                w = queue.popleft()
                if w == endWord:
                    return count
                for i in range(len(w)):
                    for j in range(26):
                        if w[: i] + chr(97 + j) + w[i + 1 : ] in words:
                            queue.append(w[: i] + chr(97 + j) + w[i + 1 : ])
                            words.remove(w[: i] + chr(97 + j) + w[i + 1 : ])
            count += 1
        return 0
                
        

        