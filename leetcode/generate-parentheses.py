class Solution(object):
    def generateParenthesis(self, n):   
        parentheses_list = []
        def recurse(curr_str, forward_bracket_counter, backward_bracket_counter):
            if len(curr_str) == 2 * n: 
                parentheses_list.append(curr_str)
                return
            
            if len(curr_str) != 0 and backward_bracket_counter < forward_bracket_counter:
                recurse(curr_str + ")", forward_bracket_counter, backward_bracket_counter + 1)
            
            if forward_bracket_counter < n: 
                recurse(curr_str + "(", forward_bracket_counter + 1, backward_bracket_counter)
        
        recurse("", 0, 0)
        return parentheses_list