class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        ashish = [0] * 26
        for char in s:
            index = ord(char) - ord('a')
            ashish[index] += 1
        ashish.sort()
        ans = 0
        for i in range(26-k):
            ans += ashish[i]
        return ans

