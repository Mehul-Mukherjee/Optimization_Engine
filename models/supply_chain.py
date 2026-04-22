from pulp import LpMinimize, LpProblem, LpVariable, lpSum, value

def solve_transport(supply, demand, costs):

    model = LpProblem("Transportation", LpMinimize)

    sources = supply['source'].tolist()
    destinations = demand['destination'].tolist()

    # Decision variables
    x = LpVariable.dicts(
        "ship",
        [(i, j) for i in sources for j in destinations],
        lowBound=0
    )

    # Objective function
    model += lpSum(
        x[(i, j)] * costs[
            (costs['source'] == i) & (costs['destination'] == j)
        ]['cost'].values[0]
        for i in sources for j in destinations
    )

    # Supply constraints
    for i in sources:
        model += lpSum(x[(i, j)] for j in destinations) <= \
                 supply.loc[supply['source'] == i, 'supply'].values[0]

    # Demand constraints
    for j in destinations:
        model += lpSum(x[(i, j)] for i in sources) >= \
                 demand.loc[demand['destination'] == j, 'demand'].values[0]

    model.solve()

    results = {
        "flows": {},
        'total_cost': float(value(model.objective))
    }

    for i in sources:
        for j in destinations:
            results["flows"][(i, j)] = x[(i, j)].value()

    return results