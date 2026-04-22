def sensitivity_analysis(base_profit_x=3, base_profit_y=5):
    results = []

    for px in range(1, 10):
        for py in range(1, 10):
            value = px * 2 + py * 3  # mock example
            results.append((px, py, value))

    return results