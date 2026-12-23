'''
309 Best Time To Buy and Sell Stock with Cooldown
https://leetcode.com/problems/best-time-to-buy-and-sell-stock-with-cooldown/description/


You are given an array prices where prices[i] is the price of a given stock on the ith day.

Find the maximum profit you can achieve. You may complete as many transactions as you like (i.e., buy one and sell one share of the stock multiple times) with the following restrictions:

After you sell your stock, you cannot buy stock on the next day (i.e., cooldown one day).

Note: You may not engage in multiple transactions simultaneously (i.e., you must sell the stock before you buy again).

Example 1:
Input: prices = [1,2,3,0,2]
Output: 3
Explanation: transactions = [buy, sell, cooldown, buy, sell]

Example 2:
Input: prices = [1]
Output: 0

Constraints:
1 <= prices.length <= 5000
0 <= prices[i] <= 1000


Solution:
1. Recursion
On any day, we can be in one of two states  - buy or sell

Buy state: we are ready to buy (but haven't decided to buy or skip)
Sell state: we are ready to buy (but haven't decided to sell or skip)

If in buy state, then we do not own a stock yet. We take either of the two actions:
    - actions = buy stock or do nothing (skip)
    - profit = max(profit due to buy, profit due to no buy)

If in sell state, then we own a stock yet. We take either of the two actions:
    - actions = sell stock or do nothing (skip)
    - profit = max(profit due to sell, profit due to no sell)

If we sell, we apply a cooldown by skipping the next day and going into the buy
state day after the next day. That is, sell today - skip tomorrow - buy day after tomorrow.

We use buy as a flag to decide whether to buy(1) or sell(0)

We compute the net profit as follows:
 - a buy transaction: deducting the buy price from the previous profit
 - a sell transaction: adding the sell price to the previous profit

Profit computation in Recursion is in line with the way profit in DP (next solution) is computed.

Time: O(2^N), Space: O(N), N = no. of elements in the prices list
(We get a TLE error because of 2^N complexity)

https://youtu.be/Xr5bTeXTJC8?t=308  (Key idea: On any day - we have buy/sell choices. Within buy/sell, we have case1 (do) and case2 (don't), 5:08-14:00)
https://youtu.be/Xr5bTeXTJC8?t=844 (coding the recursive solution)

2. DP (top down or memoization)
Memoize the code in recursion solution
Time: O(N), Space: O(N)
https://youtu.be/srh7gwtf6-U?t=2242 (JS)

3. DP (bottom up)
For each day i, we define the 2 states
buy[i] (Holding State): Max profit by end of day i holding a stock.
sell[i] (Not-Holding State): Max profit by end of day i empty-handed (not holding a stock).

Init: This is the tricky part of this DP problem. We manually int for day 0 and day 1.

On day 0, we set buy to -prices[0] (since we start with $0 profit and we spend the buy amount on day 0 to buy the stock) and we set sell to 0 since we cannot sell a stock on the 1st day if we don't already own it.
buy[0] = -prices[0]
sell[0] = 0

On day 1, if we are in buy state (ready to buy a stock), then there are 2 possible actions:
a) we were holding it yesterday and continue to hold today (no action today). Profit propagates from buy state of previous day (day 0)

b) we were not holding a stock yesterday, hence buy it today
buy[1] = max(buy[0], $0 - prices[1])

Note: $0 is the profit earned day before yesterday (day = -1). We assume profit on day = - 1 is 0, had a cooldown on day 0, and didn't do anything on day 1 (no action today). $0 is essentially the profit propagating from the sell state of day=-1, i.e. sell[-1]


On day 1, if we are in sell state (ready to sell a stock), then there are 2 possible actions:
a) No action since we sold it on day=0. Profit propagates from day 0 (sell[0]),
b) We sell it today and propagate the profit from the previous day's buy state
sell[1] = max(sell[0], buy[0] + prices[1])

----
Very important note: If we are in buy state on day i and we don't take any action, why does the profit propagates from the buy state of day-1 but not from the sell state? Likewise, if we are in sell state on day i and we don't take any action,  why does the profit propagates from the sell state of day-1 but not from the buy state?

Ans:
- buy[i] pulls from buy[i-1] when doing nothing:
To end day i holding a stock without taking any action today, you must have already owned that stock at the end of yesterday (buy[i-1]).

If you pulled from sell[i-1] and did nothing today, you would still be empty-handed—which violates the definition of buy[i]

- sell[i] pulls from sell[i-1] when doing nothing:
To end day i empty-handed without taking any action today, you must have already been empty-handed at the end of yesterday (sell[i-1])

If you pulled from buy[i-1] and did nothing today, you would still be holding a stock—which violates the definition of sell[i].

Counter-argument:
In sell[i-1], we might still be holding a stock because we might have arrived at sell[i-1] by holding a stock that we purchased on day i-2 in the buy state and then we did nothing in the sell state on day i-1 . Hence, stock holding propagates from buy[i-2] -> sell[i-1] -> sell[i]?

In sell[i-1], doing nothing means staying empty-handed, never holding a stock.
The confusion comes from mixing up the action of selling with the state of not holding a stock. Think of sell[i-1] not as "the day we sell," but strictly as the Empty-Handed State (you own 0 shares at the end of day i-1).

Why sell[i-1] can NEVER hold a stock?
Look at the two ways you can arrive at sell[i-1]:
1. Do nothing (sell[i-2]): You ended day i-2 with 0 shares, and you did nothing on day i-1. You still have 0 shares.
2. Sell (buy[i-2] + prices[i-1]): You ended day i-2 with 1 share, and you sold it on day i-1. You now have 0 shares.
In both cases, you finish day i-1 with 0 shares. It is mathematically impossible for sell[i-1] to represent a timeline where you are still holding a stock.

Likewise,
Why buy[i-1] can NEVER be empty-handed?
Look at the two ways you can arrive at buy[i-1]:
1. Do nothing (buy[i-2]): You ended Day i-2 holding 1 share. Taking no action on Day i-1 leaves your inventory unchanged. Result at end of Day i-1: 1 share.
2. Buy after cooldown (sell[i-3] - prices[i-1]): You ended Day i-3 with 0 shares (sell[i-3]), rested on Day i-2 (still 0 shares).But on Day i-1, you subtract prices[i-1], which is the transaction of purchasing 1 share. Result at end of Day i-1: 0 + 1 = 1 share.
In both cases, you finish day i-1 with 1 shares. It is mathematically impossible for buy[i-1] to represent a timeline where you are empty-handed.

Alternatively, from a coding perspective, see the comments in the skip action under buy and sell states of the recursion code.
----


For day 2 and higher:
If we are in buy state, then there are 2 possible actions:
a) No action: Propagate profits from buy state of day i-1, i.e. buy[i-1]
b) Buy today: Buy at today's price prices[i], and the buy price is deducted from the profits earned from the sell state on day i-2 (day i-1 was cooldown day)
Thus, buy[i] = max(buy[i-1], sell[i-2] - prices[i])

If we are in sell state, then there are 2 possible actions
a) No action: Propagate profits from sell state of day i-1, i.e. sell[i-1]
b) Sell today: Buy at today's price prices[i], and add the accumulated gains so far from from buy[i-1]
Thus, sold[i] = max(sell[i-1], buy[i-1] + prices[i])

Time: O(N), Space: O(N)

https://youtu.be/Xr5bTeXTJC8?t=1339 (dry run 1, 22:19 - 44:50)
https://youtu.be/Xr5bTeXTJC8?t=2767 (dry run 2, 46:07 - 52:50)
https://youtu.be/srh7gwtf6-U?t=2572 (dry run from JS, 42:52 - 50:00)

'''
from typing import List
def maxProfitcoolDown_recursion(prices: List[int]) -> int:
    ''' Time: O(2^N), Space: O(N) '''
    def recurse(index, buy, profit):
        # index: day id
        # buy: flag that decides buy (1) or sell (0)
        # profit: current gains

        # base
        if index >= N:
            return profit

        # logic
        if buy: # don't have a stock today, hence buy today or don't buy
            # buy today, sell tomorrow (day = index+1, flag = not buy)
            buy_today = recurse(index+1, False, profit - prices[index])

            # dont buy today, buy tomorrow (day = index+1, flag = buy)
            # Note: we arrive at this skip only from the skip of previous buy, # but not previous sell
            skip = recurse(index+1, True, profit)

            m = max(buy_today, skip)

        else: # already have a stock today, hence sell today or don't sell
            # sell today, buy day after tomorrow (day = index+2, buy)
            sell_today = recurse(index+2, True, profit + prices[index])

            # don't sell today, sell tomorrow (day = index+1, not buy)
            # Note: we arrive at this skip only from the skip of previous sell, # but not previous buy
            skip = recurse(index+1, False, profit)

            m = max(sell_today, skip)

        return m

    if not prices or len(prices) < 2:
        return 0
    N = len(prices)
    profit = recurse(0, True, 0)
    return profit

def maxProfitcoolDown_memo(prices: List[int]) -> int:
    ''' DP top-down (memoization)
        Time: O(2^N), Space: O(N)
    '''
    def recurse(index, buy):
        # index: day id
        # buy: flag that decides buy (1) or sell (0)
        # returns profit

        nonlocal dp
        # base
        if index >= N:
            return 0

        if dp[index][buy] is not None:
            return dp[index][buy]

        # logic
        if buy: # don't have a stock today, hence buy today or don't buy
            # buy today, sell tomorrow (day = index+1, flag = not buy)
            buy_today = - prices[index] + recurse(index+1, 0)

            # dont buy today, buy tomorrow (day = index+1, flag = buy)
            skip = 0 + recurse(index+1, 1)

            m = max(buy_today, skip)

        else: # already have a stock today, hence sell today or don't sell
            # sell today, buy day after tomorrow (day = index+2, buy)
            sell_today =  prices[index] + recurse(index+2, 1)

            # don't sell today, sell tomorrow (day = index+1, not buy)
            hold = 0 + recurse(index+1, 0)

            m = max(sell_today, hold)

        dp[index][buy] = m

        return dp[index][buy]

    if not prices or len(prices) < 2:
        return 0

    N = len(prices)
    dp = [[None, None] for _ in range(N)]
    profit = recurse(0, True)
    return profit

def maxProfitcoolDown_dp(prices: List[int]) -> int:
    ''' DP bottom up
        Time: O(N), Space: O(N)
    '''
    if not prices or len(prices) < 2:
        return 0
    N = len(prices)
    buy = [0]*N # buy[i] = net profit on day i in buy state
    sell = [0]*N # sell[i] = net profit on day i in sell state

    # init for day 0
    buy[0] = -prices[0] # we buy on day 0. (recall: in recursion, we started the recursion with buy=True)
    sell[0] = 0

    # init for day 1
    # buy[1] = max(profit by not buying on day 1, profit buying on day 1)
    buy[1] = max(buy[0], 0-prices[1])

    # sell[1] = max(profit by not selling on day 1, profit selling on day 1)
    sell[1] = max(sell[0], buy[0] + prices[1])

    # for day 2 and beyond
    for i in range(2,N):
        buy[i] = max(buy[i-1], sell[i-2] - prices[i])
        sell[i] = max(sell[i-1], buy[i-1] + prices[i])
    return sell[N-1]

# works (3-state dp)
# def maxProfitcoolDown_dp2(prices: List[int]) -> int:
#     ''' 3 state DP
#         Time: O(N), Space: O(N)
#     '''
#     if not prices or len(prices) < 2:
#         return 0
#     N = len(prices)
#     hold = [0]*N
#     rest = [0]*N
#     sold = [0]*N

#     hold[0], rest[0], sold[0] = -prices[0], 0, 0
#     for i in range(1,N):
#         rest[i] = max(rest[i-1], sold[i-1])
#         hold[i] = max(hold[i-1], rest[i-1] - prices[i])
#         sold[i] = hold[i-1] + prices[i]
#     return max(rest[N-1], sold[N-1])

def run_tests():
    tests = [([1,2,3,0,3,1,6,9], 10),
             ([1,2,3,0,2], 3),
             ([6,8,1,5,7,1,8,11,6], 14),
    ]
    for test in tests:
        prices, ans = test[0], test[1]
        print(f"\nprices = {prices}")
        for method in ['recursion', 'memo', 'dp']:
            if method == 'recursion':
                profit = maxProfitcoolDown_recursion(prices)
            elif method == 'memo':
                profit = maxProfitcoolDown_memo(prices)
            elif method == 'dp':
                profit = maxProfitcoolDown_dp(prices)
            print(f"Method {method}: profit = {profit}")
            passed = (ans==profit)
            assert passed == True, f"Test case failed"
            print(f"Pass: {passed}")
    print(f"\nDONE")

run_tests()