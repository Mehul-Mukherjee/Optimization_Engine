from utils.data_loader import load_supply_chain_data
from models.supply_chain import solve_transport

supply, demand, costs = load_supply_chain_data()

result = solve_transport(supply, demand, costs)

print("RESULT:")
print(result)