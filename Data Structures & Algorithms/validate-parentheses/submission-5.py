class Solution:
    def isValid(self, s: str) -> bool:
        stack = [] # using a list to implement a stack
        for char in s: # using a for loop
            if char in "({[": # this checks if its one of the opening brackets 
                stack.append(char) # add to top of stack
            else:
                # handle closing brackets
                if not stack: # checks if its empty
                    return False 
                opening = stack.pop()
                matches = { ')':'(','}':'{', ']':'['}

                if opening != matches[char]:
                    return False
        return not stack
        