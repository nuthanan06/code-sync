class Solution(object):
    def isPalindrome(self, s):
        string = "".join([char.lower() for char in s if char.isalnum()])
        return string == string[::-1]