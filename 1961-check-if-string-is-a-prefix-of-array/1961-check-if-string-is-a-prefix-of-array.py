class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        word=""
        for x in words:
            word+=x
            if word==s:
                return True
        return False