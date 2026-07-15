def calculate_survival_probability(scores):
    """
    Converts a list of answer scores into a survival percentage.
    """

    total_score = sum(scores)

    max_score = len(scores) * 10

    probability = round((total_score / max_score) * 100)

    probability = max(10, min(probability, 95))

    return probability