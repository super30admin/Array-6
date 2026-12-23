'''
123 Best Time to Buy and Sell Stock III
https://leetcode.com/problems/best-time-to-buy-and-sell-stock-iii/description/

You are given an array prices where prices[i] is the price of a given stock on the ith day.

Find the maximum profit you can achieve. You may complete at most two transactions.

Note: You may not engage in multiple transactions simultaneously (i.e., you must sell the stock before you buy again).

Example 1:
Input: prices = [3,3,5,0,0,3,1,4]
Output: 6
Explanation: Buy on day 4 (price = 0) and sell on day 6 (price = 3), profit = 3-0 = 3.
Then buy on day 7 (price = 1) and sell on day 8 (price = 4), profit = 4-1 = 3.

Example 2:
Input: prices = [1,2,3,4,5]
Output: 4
Explanation: Buy on day 1 (price = 1) and sell on day 5 (price = 5), profit = 5-1 = 4.
Note that you cannot buy on day 1, buy on day 2 and sell them later, as you are engaging multiple transactions at the same time. You must sell before buying again.

Example 3:
Input: prices = [7,6,4,3,1]
Output: 0
Explanation: In this case, no transaction is done, i.e. max profit = 0.

Constraints:
1 <= prices.length <= 10^5
0 <= prices[i] <= 10^5

Solution:
1. Brute Force
Complete the first pair of transactions by buying first and selling on a future day. Then after the sale, repeat the buy-sell acitivity to account for the second transaction.

Consider prices = [3,3,5,0,0,3,1,4]
Let buy1 = prices[0]
buy1 = 3, sell1 = 3, buy2 = 2, sell2 = 0,0,3,1,4
buy1 = 3, sell1 = 5, buy2 = 0, sell2 = 0,3,1,4
buy1 = 3, sell1 = 0, buy2 = 0, sell2 = 3,1,4
.
.
.
buy1 = 3, sell1 = 3, buy2 = 1, sell2 = 4

Next, move to the next buy1 = prices[1]
buy1 = 3, sell1 = 5, buy2 = 0, sell2 = 0,3,1,4
buy1 = 3, sell1 = 0, buy2 = 0, sell2 = 3,1,4
buy1 = 3, sell1 = 0, buy2 = 3, sell2 = 1,4
buy1 = 3, sell1 = 3, buy2 = 1, sell2 = 4

Next, move to the next buy1 = prices[2]
buy1 = 5, sell1 = 0, buy2 = 0, sell2 = 3,1,4
.
.
.

Time: O(N^2 * N^2) = O(N^4), Space: O(1)

https://youtu.be/e1M19caPt7c?t=2728

2. Array 1 (sub-optimal)
We extend the running min and running max approach of the previous problem "121 Best Time to Buy and Sell Stock". There we maintained 1 pair of variables (buy and sell) to complete 1 transaction (round trip activity). To account for the 2nd transactions, we introduce another pair of state variables.

Example: [3,3,5,0,0,3,1,4]
We run the algorithm of the previous problem 121 in two separate partitions
Parition 1      Partition 2         Total Time
[3]             [3,5,0,0,3,1,4]       O(2N)
[3,3]           [5,0,0,3,1,4]         O(2N)
[3,3,5]         [0,0,3,1,4]           O(2N)
...
...
...

There are N-1 such paritions. Hence, total time = O(N-1)*O(2N) = O(N^2)

This results in TLE (Time Limit Exceeded) in LeetCode.

Time: O(N^2), Space: O(1)
https://youtu.be/e1M19caPt7c?t=2947  (RK)
https://youtu.be/mGVUgr8DSoA?t=634 (JS)


3. Array 1 (optimal)
We track the lowest price to make the first buy and calculate the best first profit.

Critical Step: In the second transaction, we include the profit from the first transaction by adjusting the cost of the second buy (i.e., reduce price of second buy by the first profit). The profit from the second transaction represents the total profit from both transactions combined.

# first transaction (straightforward)
buy1 = min(buy1, prices[i])
sell1 = max(sell1, prices[i]-b1)

# second transaction
buy2 = min(buy2, prices[i]-sell1) # buy price discounted by profit from first tx
sell2 = max(sell2, prices[i]-buy2)

Time: O(N), Space: O(1)

https://youtu.be/e1M19caPt7c?t=3257 (RK)
https://youtu.be/mGVUgr8DSoA?t=1418 (JS)

Note:
In the second transaction, we could add the gains from the first transaction into the gains of the second transaction at sell 2.
# second transaction
buy2 = min(buy2, prices[i]) # buy price NOT discounted by profit from first tx
sell2 = max(sell2, prices[i]- buy2 + sell2) # add profit from first tx

However, this would be incorrect because:
b2 = min(b2, prices[i]) simply finds the lowest price in the entire array (making b2 identical to b1).

Later, s2 = max(s2, prices[i] - b2 + s1) uses that global minimum b2 even if b2 occurred before the transaction that generated s1.

Counterexample: prices = [1, 5, 2, 8]
Expected: (5 - 1) + (8 - 2) = 10

Actual:
At index 0 (1): b1 = 1, s1 = 0, b2 = 1, s2 = 0
At index 1 (5): b1 = 1, s1 = 4, b2 = 1, s2 = 5 - 1 + 4 = 8 (Already DOUBLE-COUNTING the [1, 5] trade!)
At index 3 (8): b1 = 1, s1 = 7 (8-1)
                b2 = 1, s2 = 8 - 1 + 7 = 14  (DOUBLE-COUNTING b2 = 1 from day 0, plus s1 = 7 from day 3)

'''
from typing import List

# solution only for reference; instead start with the brute force solution
def maxProfit3_recursion(prices: List[int]) -> int:
    ''' Time: O(2^N), Space: O(N) '''
    def recurse(prices, index, buy, profit, k):
        if index == N or k == 0:
            return profit

        if buy:
            # buy because we are NOT already holding a share
            case1 = recurse(prices, index+1, 0, profit - prices[index], k)
            # we set profit = profit - prices[index], since after the buying
            # the stock our account is down by the purchase price of the stock

            # dont buy (skip)
            case2 = recurse(prices, index+1, 1, profit, k)
        else: # can't buy because we are already holding a share
            # sell because we are already holding a share
            case1 = recurse(prices, index+1, 1,  profit + prices[index], k-1)
            # dont sell (skip)
            case2 = recurse(prices, index+1, 0, profit, k)

        m = max(case1, case2) # max of the two profits
        return m

    N = len(prices)
    if N <= 1:
        return 0
    k = 2
    profit = recurse(prices, 0, 1, 0, k)
    return profit

def maxProfit3_array1(prices: List[int]) -> int:
    ''' Time: O(N^2), Space: O(1) '''
    def maxProfit_one_transaction(prices: List[int], low, high) -> int:
        ''' Time: O(N), Space: O(1)
            Code from LC: 121 Best Time to Buy and Sell Stock - 1
        '''
        N = len(prices)

        if low >= N-1:
            return 0

        buy = float('inf')
        sell = 0 # this is actually profit, not sell price
        for i in range(low, high+1):
            buy = min(buy, prices[i])
            sell = max(sell, prices[i] - buy)

        return sell

    N = len(prices)
    result = 0
    for i in range(N): # O(N)
        curr = maxProfit_one_transaction(prices, 0, i) + maxProfit_one_transaction(prices, i+1, N-1) # O(2N)
        result = max(result, curr)
    return result



def maxProfit3_array2(prices: List[int]) -> int:
    ''' Time: O(N), Space: O(1) '''
    if not prices:
        return 0
    N = len(prices)
    b1, s1 = float('inf'), 0 # buy1, sell1
    b2, s2 = float('inf'), 0 # buy2, sell2
    for i in range(N):
        b1 = min(b1, prices[i])
        s1 = max(s1, prices[i]-b1)
        b2 = min(b2, prices[i]-s1)
        s2 = max(s2, prices[i]-b2)
    return s2

def run_tests():
    tests = [([3,3,5,0,0,3,1,4], 6),
             ([1,2,3,4,5], 4),
             ([7,6,4,3,1], 0),
             ([1, 5, 2, 8], 10),
    ]
    for test in tests:
        prices, ans = test[0], test[1]
        print(f"\nprices = {prices}")
        for method in ['recursion', 'array1', 'array2']:
            if method == 'recursion':
                profit = maxProfit3_recursion(prices)
            elif method == 'array1':
                profit = maxProfit3_array1(prices)
            elif method == 'array2':
                profit = maxProfit3_array2(prices)
            print(f"Method {method}: max profit = {profit}")
            passed = (ans == profit)
            assert passed == True, f"Test case failed"
            print(f"Pass: {passed}")
    print(f"\nDONE")

run_tests()