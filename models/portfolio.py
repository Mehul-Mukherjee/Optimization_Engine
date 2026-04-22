import numpy as np
from scipy.optimize import minimize

def portfolio_optimization(returns, cov_matrix, risk_aversion=0.5):
    n = len(returns)

    def objective(weights):
        portfolio_return = np.dot(weights, returns)
        portfolio_risk = np.dot(weights.T, np.dot(cov_matrix, weights))
        return -portfolio_return + risk_aversion * portfolio_risk

    constraints = ({'type': 'eq', 'fun': lambda w: np.sum(w) - 1})
    bounds = [(0, 1) for _ in range(n)]

    init_guess = np.ones(n) / n

    result = minimize(objective, init_guess, bounds=bounds, constraints=constraints)

    return result.x