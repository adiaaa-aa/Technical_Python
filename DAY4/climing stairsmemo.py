def climb(n,dp):
    if n==1 or n==0:
        return 1
    if dp[n]!=-1:
        return dp[n]
    dp[n]=climb(n-1,dp)+climb(n-dp)
    return dp[n]
