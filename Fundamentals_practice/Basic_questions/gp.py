def nthTerm(self, a, r, n):
		# code here
    ans = a

    for i in range(1, n):
        ans = ans * r

    return ans % 1000000007