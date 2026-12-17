import random
import secrets


pending_pairs = {}


def choose_balanced_pair(appearance_counts, random_choice=None):
    random_choice = random_choice or random.choice
    names = list(appearance_counts)
    if len(names) < 2:
        raise ValueError("At least two colours are required")

    minimum = min(appearance_counts.values())
    eligible = [name for name in names if appearance_counts[name] == minimum]
    if len(eligible) < 2:
        minimum_count = appearance_counts[eligible[0]]
        eligible = [name for name in names if appearance_counts[name] <= minimum_count + 1]

    first = random_choice(eligible)
    remaining = [name for name in eligible if name != first]
    if not remaining:
        remaining = [name for name in names if name != first]
    second = random_choice(remaining)
    return first, second
