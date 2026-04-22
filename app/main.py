import streamlit as st

from app.solver import run_supply_chain
from app.visualization import plot_flows


# -----------------------------
# Page Config
# -----------------------------
st.set_page_config(
    page_title="Optimization Engine",
    layout="wide"
)

st.title("🚀 Optimization Engine")
st.markdown("### Linear Programming + Supply Chain Optimization Dashboard")


# -----------------------------
# Sidebar
# -----------------------------
option = st.sidebar.selectbox(
    "Choose Optimization Model",
    ["Supply Chain"]
)


# -----------------------------
# Supply Chain Module
# -----------------------------
if option == "Supply Chain":

    st.header("📦 Supply Chain Optimization Model")

    st.write("""
    This model minimizes transportation cost between factories and warehouses
    using Linear Programming (CBC Solver).
    """)

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Model Controls")

        run_button = st.button("▶ Run Optimization")

    with col2:
        st.subheader("System Status")
        st.info("Ready to optimize supply chain network")


    # -----------------------------
    # Run Optimization
    # -----------------------------
    if run_button:

        with st.spinner("Solving optimization model..."):
            result = run_supply_chain()

        st.success("Optimization Completed!")

        # -----------------------------
        # Results Section
        # -----------------------------
        st.subheader("📊 Results")

        col3, col4 = st.columns(2)

        with col3:
            st.write("### Optimal Flows")
            st.json(result["flows"])

        with col4:
            st.write("### Total Cost")
            st.metric("Minimized Cost", f"{result['total_cost']:.2f}")


        # -----------------------------
        # Visualization
        # -----------------------------
        st.subheader("📈 Network Visualization")

        plot_flows(result)