from pulp import LpMaximize, LpProblem, LpVariable, value

def solve_lp():
    model = LpProblem("LP_Model", LpMaximize)

    x = LpVariable("x", lowBound=0)
    y = LpVariable("y", lowBound=0)

    # example objective
    model += 3*x + 2*y

    # constraints
    model += x + y <= 10
    model += x <= 6
    model += y <= 8

    model.solve()

    return {
        "x": x.value(),
        "y": y.value(),
        "objective": value(model.objective)
    }