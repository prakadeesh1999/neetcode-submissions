class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        
        freq = [0]*26

        for char in s:
            index = ord(char) - ord('a')
            freq[index] += 1
        
        for char in t:
            index = ord(char) - ord('a')
            freq[index] -=1
        
        return all(value == 0 for value in freq)