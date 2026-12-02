def eng_kam_tanga(tangalar: list[int], summa: int) -> int:
    if summa < 0:
        raise ValueError("Summa manfiy bo'lmasligi kerak")

    inf = float("inf")
    dp = [inf] * (summa + 1)
    dp[0] = 0

    for s in range(1, summa + 1):
        for t in tangalar:
            if t <= s and dp[s - t] != inf:
                if dp[s - t] + 1 < dp[s]:
                    dp[s] = dp[s - t] + 1

    return -1 if dp[summa] == inf else int(dp[summa])


if __name__ == "__main__":
    print(eng_kam_tanga([1, 5, 6, 9], 11))
    print(eng_kam_tanga([1, 3, 4], 6))
