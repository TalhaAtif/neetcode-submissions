class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded = ""
        for i in strs:
            encoded = encoded + str(len(i)) + '#' + i
        return encoded

        
    def decode(self, s: str) -> List[str]:
        curr = 0
        strs = []
        length = ''
        while curr < len(s):
            print(curr, s[curr])
            if s[curr] != '#':
                length += s[curr]
                curr += 1
            else:
                strs.append(""+s[curr+1:curr+int(length)+1])
                curr += int(length)+1
                length = ''
        return strs