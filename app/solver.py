# app/solver.py

import numpy as np

from models.linear_program import solve_lp
from models.integer_program import solve_ilp
from models.portfolio import portfolio_optimization
from models.supply_chain import solve_transport
from utils.data_loader import load_supply_chain_data


# -------------------------
# LINEAR PROGRAMMING
# -------------------------
def run_lp(c1=None, c2=None, constraints=None):
    """
    Wrapper for linear programming model.
    If inputs are not provided, uses default model inside solve_lp.
    """
    return solve_lp(c1, c2, constraints)


# -------------------------
# INTEGER PROGRAMMING
# -------------------------
def run_ilp():
    """
    Runs integer programming model.
    """
    return solve_ilp()


# -------------------------
# PORTFOLIO OPTIMIZATION
# -------------------------
def run_portfolio():
    """
    Mean-variance portfolio optimization demo.
    """

    returns = np.array([0.1, 0.2, 0.15])

    cov = np.array([
        [0.005, -0.010, 0.004],
        [-0.010, 0.040, -0.002],
        [0.004, -0.002, 0.023]
    ])

    weights = portfolio_optimization(returns, cov)

    return {
        "weights": weights.tolist()
    }


# -------------------------
# SUPPLY CHAIN OPTIMIZATION
# -------------------------
def run_supply_chain():
    """
    Transport / supply chain optimization model.
    """

    supply, demand, costs = load_supply_chain_data()

    result = solve_transport(supply, demand, costs)

    return {
        "flows": result["flows"],
        "total_cost": float(result["total_cost"])
    }