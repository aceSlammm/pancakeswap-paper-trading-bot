import math


def moving_average(values: list[float], window: int) -> list[float]:
    if window > len(values):
        raise ValueError("window cannot be larger than the price list")

    result: list[float] = []
    for index in range(len(values)):
        if index + 1 < window:
            result.append(float("nan"))
        else:
            result.append(sum(values[index - window + 1:index + 1]) / window)
    return result


def crossover_signal(prices: list[float], fast_window: int = 2, slow_window: int = 4) -> list[int]:
    if fast_window >= slow_window:
        raise ValueError("fast_window must be smaller than slow_window")

    fast = moving_average(prices, fast_window)
    slow = moving_average(prices, slow_window)
    signals = [0] * len(prices)

    for index in range(1, len(prices)):
        previous_valid = math.isfinite(fast[index - 1]) and math.isfinite(slow[index - 1])
        current_valid = math.isfinite(fast[index]) and math.isfinite(slow[index])
        if not previous_valid or not current_valid:
            continue

        previous = fast[index - 1] - slow[index - 1]
        current = fast[index] - slow[index]

        if previous <= 0 and current > 0:
            signals[index] = 1
        elif previous >= 0 and current < 0:
            signals[index] = -1

    return signals
