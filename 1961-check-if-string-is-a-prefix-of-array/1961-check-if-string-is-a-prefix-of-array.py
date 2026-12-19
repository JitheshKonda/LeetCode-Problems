class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        prefix = ""
        for word in words:
            prefix += word
            if prefix == s:
                return True
            # No point continuing once we're already longer than s
            if len(prefix) > len(s):
                return False
        return False