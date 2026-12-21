class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded_string = ""
        for s in strs:
            length = len(s)
            encoded_string += str(length)+"#"+s
        return encoded_string

    def decode(self, s: str) -> List[str]:
        result = []
        i = 0
        while i < len(s):
            delimiter_index = s.find("#",i)
            length = int(s[i:delimiter_index])
            start = delimiter_index+1
            word = s[start:start+length]
            result.append(word)
            i = start + length
        return result
