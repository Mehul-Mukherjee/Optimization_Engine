from pulp import LpProblem, LpVariable, LpMaximize, LpBinary, value

def solve_ilp():
    model = LpProblem("Integer_Optimization", LpMaximize)

    x = LpVariable("x", lowBound=0, cat="Integer")
    y = LpVariable("y", lowBound=0, cat="Binary")

    model += 5 * x + 10 * y

    model += x <= 10
    model += x - 5 * y <= 0

    model.solve()

    return {
        "x": x.value(),
        "y": y.value(),
        "objective": value(model.objective)
    }