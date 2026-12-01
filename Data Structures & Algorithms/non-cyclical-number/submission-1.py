class Solution:
    def isHappy(self, n: int) -> bool:
        seen = set()
        while True:
            if n == 1:
                return True
            if n in seen:
                return False
            seen.add(n) 
            n = str(n) 
            temp = 0 
            for item in n: 
                temp += int(item)**2
            n = temp 
            #print(seen, n) 
