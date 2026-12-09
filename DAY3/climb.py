

class Solution:
    def clim(self, n):
        if n <= 2:
            return n
        else:
            return self.clim(n-1) + self.clim(n-2)

obj = Solution()
print(obj.clim(5))
