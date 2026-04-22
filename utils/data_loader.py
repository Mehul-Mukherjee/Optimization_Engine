import pandas as pd

def load_supply_chain_data():
    supply = pd.read_csv("data/supply.csv")
    demand = pd.read_csv("data/demand.csv")
    costs = pd.read_csv("data/costs.csv")

    return supply, demand, costs