'''
Your client, SuperHappySurveys.com, runs satisfaction surveys. They don't trust all those math libraries 
in various programming languages though and want to build their own function libraries. They have tasked 
you with building a function in your favorite language that takes in an array of numbers representing results 
of a survey question 1-10 across an unknown number of respondents and return the mode, the most common recurring value.
If their are multiple values that occur at the highest frequency then the highest number among them should be returned. 
You may use any programming language  you're familiar with to write the function.
 
Examples: 
Input: [1, 4, 5, 3, 1, 8, 5, 1, 3, 2, 9, 10] 
Output: 1
 
Input: [6, 6, 4, 4, 5, 10, 3]
Output: 6
'''

from collections import defaultdict

nums = []

freq = {}

for num in nums:
    freq[num] = freq.get(num, 0) + 1

keys = freq.keys()

res = 0
cnt = 0

for k in keys:
    if freq[k] > cnt:
        res = k
        cnt = freq[k]
    elif freq[k] == cnt:
        res = max(k, res)

print(res)
    
        






            