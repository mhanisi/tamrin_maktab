
import sys
sys.setrecursionlimit(10**7)
input = sys.stdin.readline

def count_pairs(prefix, K):
    """
    Counts the number of pairs (i < j) such that:
        |prefix[j] - prefix[i]| > K

    Uses a modified merge sort algorithm to count valid pairs
    in O(n log n) time.

    Parameters
    ----------
    prefix : list[int]
        Prefix sum array of the original input array.
    K : int
        Threshold value.

    Returns
    -------
    int
        Number of valid pairs satisfying the condition.
    """
    def merge_sort(arr):
        """
        Recursively sorts the array and counts valid pairs
        using divide and conquer.

        Returns
        -------
        tuple (sorted_array, count)
        """
        n = len(arr)
        if n <= 1:
            return arr, 0

        mid = n // 2
        left, c1 = merge_sort(arr[:mid])
        right, c2 = merge_sort(arr[mid:])

        count = c1 + c2

        j1 = j2 = 0
        for x in left:
            while j1 < len(right) and right[j1] - x <= K:
                j1 += 1
            count += len(right) - j1

        for x in left:
            while j2 < len(right) and right[j2] - x < -K:
                j2 += 1
            count += j2

        merged = []
        i = j = 0
        while i < len(left) and j < len(right):
            if left[i] <= right[j]:
                merged.append(left[i])
                i += 1
            else:
                merged.append(right[j])
                j += 1

        merged.extend(left[i:])
        merged.extend(right[j:])

        return merged, count

    _, result = merge_sort(prefix)
    return result


def main():
    T = int(input().strip())
    results = []

    for _ in range(T):
        n, K = map(int, input().split())
        A = list(map(int, input().split()))

        prefix = [0]
        for num in A:
            prefix.append(prefix[-1] + num)

        results.append(count_pairs(prefix, K))

    for res in results:
        print(res)


if __name__ == "__main__":
    main()
