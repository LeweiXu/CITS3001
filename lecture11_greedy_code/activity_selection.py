#! /usr/bin/env python3


# Greedy activity selection
def activity_selection(activities: list[tuple[int, int]]) -> list:
    activities.sort(key=lambda a: a[1])  # Sort by finish time
    result = []
    t, _ = activities[0]  # Start from earliest time
    for ai in activities:
        si, fi = ai
        if si >= t:  # Otherwise we skip ai, discarding it
            result.append(ai)
            t = fi
    return result


def main():
    activities = [(6, 9), (1, 10), (2, 4), (1, 7), (5, 6), (8, 11), (9, 11)]
    print(f'activities = {activities}')
    result = activity_selection(activities)
    print(f'activity_selection(activities) = {result}')


if __name__ == '__main__':
    main()
