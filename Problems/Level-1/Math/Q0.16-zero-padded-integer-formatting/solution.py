"""
Problem: Q0.16 - Zero Padded Integer Formatting
Category: Math
Difficulty: Beginner
Level: Level 1
Track: CCD
Tags: .c, programming
Platform: SEED-IT Platform (https://seed-it.com)
Date Solved: 2026-12-22
Language: python3
Test Cases: 30 / 30 Passed (100%)
"""

a,b=map(int,input().split())
print(a,end="")
print(f"{b:017d}")
