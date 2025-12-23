# Enter your code here. Read input from STDIN. Print output to STDOUT
#!/bin/python3

import sys
import os

def solve():
    n = int(input().strip())   # number of words
    words = []
    for _ in range(n):
        words.append(input().strip())
    
    # Dictionary to store counts
    counts = {}
    # List to preserve order of first appearance
    order = []
    
    for w in words:
        if w not in counts:
            counts[w] = 1
            order.append(w)
        else:
            counts[w] += 1
    
    # Output
    print(len(order))  # number of distinct words
    print(' '.join(str(counts[w]) for w in order))  # counts in order

if __name__ == '__main__':
    solve()
