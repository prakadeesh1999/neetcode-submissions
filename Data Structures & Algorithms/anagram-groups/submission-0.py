class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        grouped_anagrams = {}
        for original_word in strs:
            sorted_key = "".join(sorted(original_word))
            if sorted_key in grouped_anagrams:
                grouped_anagrams[sorted_key].append(original_word)
            else:
                grouped_anagrams[sorted_key] = [original_word]
        return list(grouped_anagrams.values())