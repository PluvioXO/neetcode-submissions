class Solution:
    def reverseString(self, s: List[str]) -> None:
        """
        Do not return anything, modify s in-place instead.
        """
        b = s[::-1]
        ptr = 0 
        while ptr < len(s):
            s[ptr] = b[ptr]
            ptr += 1
            