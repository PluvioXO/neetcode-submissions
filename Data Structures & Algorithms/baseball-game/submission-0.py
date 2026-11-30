class Solution:
    def calPoints(self, operations: List[str]) -> int:
        sep = [] 
        ptr = 0 
        while ptr < len(operations):
            current = operations[ptr]
            if current == "+":
                a = sep[-1]
                b = sep[-2]
                sep.append(a+b)
            elif current == "D":
                a = sep[-1]
                sep.append(a*2)
            elif current == "C":
                sep.pop()
            else:
                sep.append(int(current))
            ptr += 1 
        return sum(sep)