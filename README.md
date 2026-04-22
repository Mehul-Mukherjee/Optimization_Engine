📦 Optimization Engine

A modular Operations Research + Optimization system built in Python that solves real-world problems in:

🚚 Supply Chain Optimization (Transportation Problem)
📊 Linear Programming (LP)
🔢 Integer Programming (ILP)
📈 Portfolio Optimization (Mean-Variance Model)
📉 Interactive Visualization via Streamlit

The project demonstrates how mathematical optimization techniques can be applied to logistics, finance, and decision-making systems.

🚀 Features
🧠 Optimization Models
Linear Programming (PuLP-based solver)
Integer Programming (Binary & discrete decision modeling)
Supply Chain Optimization (Transportation cost minimization)
Portfolio Optimization (Risk-return trade-off using covariance matrices)
📊 Interactive Dashboard
Built using Streamlit
Real-time optimization execution
Dynamic result visualization
Supply chain flow display
📦 Data Handling
CSV-based dataset support
Clean modular data loader
Easily extendable to real-world datasets (logistics, finance, etc.)
📈 Visualization
Matplotlib-based flow visualization
Network-style supply chain representation
Streamlit-rendered plots
🏗️ Project Structure
Optimization_Engine/
│
├── app/
│   ├── main.py              # Streamlit UI
│   ├── solver.py            # Unified optimization runner
│   └── visualization.py     # Plotting & graphs
│
├── models/
│   ├── linear_program.py    # LP solver
│   ├── integer_program.py   # ILP solver
│   ├── portfolio.py         # Portfolio optimization
│   └── supply_chain.py     # Transportation model
│
├── utils/
│   └── data_loader.py       # CSV loading utilities
│
├── data/
│   ├── supply.csv
│   ├── demand.csv
│   └── costs.csv
│
├── requirements.txt
└── README.md
⚙️ Installation
1. Clone repository
git clone https://github.com/Mehul-Mukherjee/Optimization_Engine.git
cd Optimization_Engine
2. Create virtual environment
python -m venv venv
source venv/bin/activate   # Mac/Linux
3. Install dependencies
pip install -r requirements.txt
▶️ Run the Application
PYTHONPATH=. python -m streamlit run app/main.py

Then open:

http://localhost:8501
📊 Example Use Case
Supply Chain Optimization

Minimizes transportation cost between factories and warehouses.

Input:

Factory supply capacities
Warehouse demand
Cost matrix

Output:

Optimal shipment plan
Minimum total cost
Flow visualization
🧮 Mathematical Foundations
📉 Linear Programming

Optimizes a linear objective under constraints:

Resource allocation
Cost minimization
🔢 Integer Programming

Handles discrete decisions:

Binary selection problems
Assignment optimization
📦 Transportation Model

Minimizes:

Total Cost=∑c
ij
	​

x
ij
	​


Subject to:

Supply constraints
Demand constraints
📈 Portfolio Optimization

Maximizes return while minimizing risk:

Mean-variance optimization
Covariance-based risk modeling
🛠️ Tech Stack
Python 🐍
PuLP (Optimization Solver)
NumPy (Numerical computing)
Matplotlib (Visualization)
Streamlit (Web UI)
CBC Solver (Backend LP solver)
📷 Screenshots

(Add Streamlit screenshots here for better GitHub presentation)

🔮 Future Improvements
🔥 Real-time interactive sliders for constraints
🌐 Network graph animation for logistics flow
📊 Scenario comparison dashboard (A/B testing models)
☁️ Cloud deployment (Streamlit Cloud / AWS)
📦 REST API wrapper for optimization engine
👨‍💻 Author

Mehul Mukherjee

GitHub: Mehul-Mukherjee