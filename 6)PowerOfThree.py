class solution:
    def powerOfthree(self, n):
        if n<=0:
            return False
        if n==1:
            return True
        if n%3!=0:
            return False
        return (self.powerOfthree(n//3))
ob1 = solution()
print(ob1.powerOfthree(15))