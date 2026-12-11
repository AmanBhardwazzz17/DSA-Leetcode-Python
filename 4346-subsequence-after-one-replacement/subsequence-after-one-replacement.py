class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n, m = len(s), len(t)
        
        # Agar s pehle se t se bada hai, toh subsequence ban hi nahi sakta
        if n > m:
            return False
            
        # 1. Left se Right check karo: s ka har hissa t mein kahan tak match hota hai
        pref = [m] * n
        j = 0
        for i in range(n):
            while j < m and t[j] != s[i]:
                j += 1
            if j < m:
                pref[i] = j
                j += 1
                
        # Agar bina kuch badle poora s match ho gaya, toh seedha True
        if pref[n - 1] < m:
            return True
            
        # 2. Right se Left check karo: s ka peeche waala hissa t mein kahan se shuru hota hai
        suff = [-1] * n
        j = m - 1
        for i in range(n - 1, -1, -1):
            while j >= 0 and t[j] != s[i]:
                j -= 1
            if j >= 0:
                suff[i] = j
                j -= 1
                
        # 3. Har ek index 'k' ko replace karke dekho
        for k in range(n):
            left_end = pref[k - 1] if k > 0 else -1
            right_start = suff[k + 1] if k + 1 < n else m
            
            # Beech mein kam se kam 1 character ki jagah honi chahiye
            if left_end + 1 < right_start:
                return True
                
        return False

        