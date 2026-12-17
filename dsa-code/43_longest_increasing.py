def length_of_lis(nums):
    # dp[i] = length of the longest increasing run that ends at nums[i]
    dp = [1] * len(nums)
    for i in range(len(nums)):
        for j in range(i):
            if nums[j] < nums[i]:
                dp[i] = max(dp[i], dp[j] + 1)
    return max(dp) if nums else 0


assert length_of_lis([10, 9, 2, 5, 3, 7, 101, 18]) == 4  # 2, 3, 7, 18
assert length_of_lis([0, 1, 0, 3, 2, 3]) == 4
assert length_of_lis([7, 7, 7]) == 1  # equal values do not count as increasing
print("43 python ok")
