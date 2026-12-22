class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: list[str]) -> int:
        words = set(wordList)
        if endWord not in words:
            return 0
        queue = deque([beginWord])
        if beginWord in words:
            words.remove(beginWord)
        count = 1
        while queue:
            
            size = len(queue)
            for _ in range(size):
                w = queue.popleft()
                if w == endWord:
                    return count
                for i in range(len(w)):
                    new_word = list(w)
                    for j in range(26):
                        new_word[i] = chr(97 + j)
                        s = "".join(new_word)
                        if s in words:
                            queue.append(s)
                            words.remove(s)
            count += 1
        return 0
                
        

        