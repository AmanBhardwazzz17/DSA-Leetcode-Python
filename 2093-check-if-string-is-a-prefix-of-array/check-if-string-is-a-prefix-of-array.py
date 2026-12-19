class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        a = ""
        for i in range(len(words)):
            a += words[i]
            if a == s:
                return True
        return False

        