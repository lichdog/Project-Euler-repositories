"""Count how many month-opening days fell on a Sunday during 1901-2000.

Approach: Walk month by month from 1 Jan 1900 (a Monday), advancing the weekday by each month's length with the leap-year rule.
Answer: 171
"""
def is_leap(year):
    return year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)

def solve():
    month_lengths = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
    weekday = 0  # 0 = Monday, for 1 January 1900
    count = 0
    for year in range(1900, 2001):
        for month in range(12):
            if year >= 1901 and weekday == 6:  # Sunday
                count += 1
            days = month_lengths[month] + (1 if month == 1 and is_leap(year) else 0)
            weekday = (weekday + days) % 7
    return count


if __name__ == "__main__":
    print(solve())
