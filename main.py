import os
import sys
from bisect import bisect_right


def frontier(items, capacity):
    pairs = [(0, 0)]
    for weight, value in items:
        pairs += [(w + weight, v + value) for w, v in pairs
                  if w + weight <= capacity]
    pairs.sort()
    weights = []
    values = []
    best = -1
    for weight, value in pairs:
        if value > best:
            weights.append(weight)
            values.append(value)
            best = value
    return weights, values


def solve(items, capacity, total_weight, total_value):
    if not items:
        return 0
    if total_weight <= capacity:
        return total_value

    # Equal-weight multiplicity pruning is safe for 0/1 items. Individual
    # item dominance is not: an optimum can contain both dominating items.
    if len(items) > 1000:
        items.sort(reverse=True)
        kept = []
        previous = -1
        for weight, value in items:
            if weight != previous:
                previous = weight
                remaining = capacity // weight
            if remaining:
                kept.append((weight, value))
                remaining -= 1
        items = kept
        total_value = sum(v for w, v in items)

    n = len(items)
    if n <= 30:
        middle = n // 2
        left_w, left_v = frontier(items[:middle], capacity)
        right_w, right_v = frontier(items[middle:], capacity)
        best = 0
        search = bisect_right
        for weight, value in zip(left_w, left_v):
            candidate = value + right_v[search(right_w, capacity - weight) - 1]
            if candidate > best:
                best = candidate
        return best

    if capacity <= total_value:
        end = capacity + 1
        dp = [0] * end
        for weight, value in items:
            dp[weight:] = [a if a >= b + value else b + value for a, b in
                           zip(dp[weight:], dp[:end - weight])]
        return dp[capacity]

    end = total_value + 1
    dp = [capacity + 1] * end
    dp[0] = 0
    for weight, value in items:
        dp[value:] = [a if a <= b else b for a, b in
                      zip(dp[value:], [x + weight for x in dp[:end - value]])]
    for value in range(total_value, -1, -1):
        if dp[value] <= capacity:
            return value


def main():
    input_dir = os.environ.get('KNAPSACK_INPUT_DIR', '/input')
    output_dir = os.environ.get('KNAPSACK_OUTPUT_DIR', '/output')
    try:
        filename = next((name for name in os.listdir(input_dir)
                         if name.endswith('.in')), None)
    except FileNotFoundError:
        filename = None
    if filename is None:
        data = sys.stdin.buffer.read().split()
    else:
        with open(os.path.join(input_dir, filename), 'rb') as source:
            data = source.read().split()
    numbers = iter(map(int, data))
    answers = []
    for _ in range(next(numbers)):
        count = next(numbers)
        capacity = next(numbers)
        items = []
        total_weight = total_value = 0
        for _ in range(count):
            weight = next(numbers)
            value = next(numbers)
            if weight <= capacity and value:
                items.append((weight, value))
                total_weight += weight
                total_value += value
        answers.append(str(solve(items, capacity, total_weight, total_value)))
    result = '\n'.join(answers) + '\n'
    if filename is None:
        sys.stdout.write(result)
    else:
        os.makedirs(output_dir, exist_ok=True)
        with open(os.path.join(output_dir, filename[:-3] + '.out'), 'w') as target:
            target.write(result)


if __name__ == '__main__':
    main()
