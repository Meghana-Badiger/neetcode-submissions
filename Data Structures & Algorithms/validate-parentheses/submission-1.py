class Solution:
    def isValid(self, s: str) -> bool:
        stk={")":"(", "}": "{" , "]":"["}
        stack=[]

        for i in s:
            if i in stk:
                if stack and stack[-1]==stk[i]:
                    stack.pop()
                else:
                    return False
            else:
                stack.append(i)

        return True if not stack else False



        