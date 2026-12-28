class Solution:
    def isPalindrome(self, x: int) -> bool:
        
        ans = 0 
        temp = x
        if x < 0 :
            return False
        while x != 0:
            digit = x % 10 
            ans = ans * 10 + digit 
            x = x // 10 
        if temp == ans :
            
          return True
        else :
            return False