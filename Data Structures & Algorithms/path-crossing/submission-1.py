class Solution:
    def isPathCrossing(self, path: str) -> bool:
        mySet = set()
        mySet.add("0, 0")
        curr = [0,0]
        for c in path:
            if c == "N":
                curr[1] -= 1
            if c == "E":
                curr[0] += 1
            if c == "S":
                curr[1] += 1
            if c == "W":
                curr[0] -= 1
            key = str(curr[0]) + ", " + str(curr[1])
            if key in mySet:
                return True
            mySet.add(key)
        return False
            
        
        