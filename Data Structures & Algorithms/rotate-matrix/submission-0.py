import copy; 
class Solution:
    def rotate(self, matrix: List[List[int]]) -> None:
        original = deepcopy(matrix)
        # make a blank template with the same dimensions.
        # map x -> y, y -> -x 
        #print(original, matrix)
        ptrY = 0
        while ptrY < len(matrix): 
            ptrX = 0 
            while ptrX < len(matrix[ptrY]): 
                #print("y", ptrY,"x", ptrX, matrix[len(matrix)-1-ptrX][ptrY])
                matrix[ptrY][ptrX] = original[len(matrix)-1-ptrX][ptrY]
                ptrX += 1 
            ptrY += 1
        