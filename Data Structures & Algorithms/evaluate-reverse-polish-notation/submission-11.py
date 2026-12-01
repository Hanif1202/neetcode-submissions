import operator
from collections import deque
class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        OPS = {'+': operator.add,'-': operator.sub,'*': operator.mul,'/': operator.truediv}
        output = 0
        stack = deque()

        for token in tokens:
            if token in OPS:
                operand = OPS[token]
                result = int(operand(stack[-2],stack[-1]))
                stack.pop()
                stack.pop()
                stack.append(result)
                
                
            else:
                stack.append(int(token))
                
        return stack[0]