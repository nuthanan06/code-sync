class Solution(object):
    def evalRPN(self, tokens):
        stack = []

        for token in tokens: 
            if token == "+" or token == "*" or token == "/" or token == "-": 
                number1 = stack.pop()
                number2 = stack.pop()
                if token == "+": 
                    stack.append(number2 + number1)
                if token == "*":
                    stack.append(number2 * number1)
                if token == "/":
                    stack.append(int(float(number2)/number1))
                if token == "-":
                    stack.append(number2 - number1)
            
            else:
                stack.append(int(token))
        
        return stack[-1]