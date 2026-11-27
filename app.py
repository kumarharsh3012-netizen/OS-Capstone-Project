
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

from algorithms.first_fit import first_fit
from algorithms.best_fit import best_fit
from algorithms.worst_fit import worst_fit
from utils.calculations import calculate_metrics
from utils.validation import validate_input

st.set_page_config(
    page_title="Memory Allocation Analyzer",
    page_icon="🧠",
    layout="wide"
)

st.markdown("""
<style>
.stApp {
    background-color: #101827;
    color: #ffffff;
}
[data-testid="stSidebar"] {
    background-color: #172338;
}
[data-testid="stMetric"] {
    background-color: #1c2b42;
    padding: 18px;
    border-radius: 12px;
}
h1, h2, h3 {
    color: #60a5fa;
}
</style>
""", unsafe_allow_html=True)

st.title("Memory Allocation & Fragmentation Analyzer")
st.caption("Operating Systems | Memory Management Simulation")

st.sidebar.title("Simulation Settings")

block_input = st.sidebar.text_input(
    "Memory Blocks (KB)",
    "100, 500, 200, 300, 600"
)

process_input = st.sidebar.text_input(
    "Process Sizes (KB)",
    "212, 417, 112, 426"
)

st.sidebar.info(
    "Enter comma-separated positive integers."
)

def parse_values(value):
    return [int(x.strip()) for x in value.split(",")]

if st.sidebar.button("Run Simulation", use_container_width=True):

    try:
        blocks = parse_values(block_input)
        processes = parse_values(process_input)

        valid, message = validate_input(blocks, processes)

        if not valid:
            st.error(message)
            st.stop()

        algorithms = {
            "First Fit": first_fit,
            "Best Fit": best_fit,
            "Worst Fit": worst_fit
        }

        results = {}

        for name, algorithm in algorithms.items():
            allocation, memory = algorithm(blocks, processes)

            metrics = calculate_metrics(
                blocks,
                processes,
                allocation,
                memory
            )

            results[name] = {
                "allocation": allocation,
                "memory": memory,
                "metrics": metrics
            }

        st.session_state["results"] = results
        st.session_state["blocks"] = blocks
        st.session_state["processes"] = processes

    except ValueError:
        st.error("Please enter valid integers separated by commas.")

    except Exception as e:
        st.error(f"An unexpected error occurred: {e}")

if "results" in st.session_state:

    results = st.session_state["results"]
    blocks = st.session_state["blocks"]
    processes = st.session_state["processes"]

    st.divider()
    st.header("Overall Memory Information")

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Memory", f"{sum(blocks)} KB")
    col2.metric("Total Processes", len(processes))
    col3.metric("Memory Blocks", len(blocks))

    st.divider()
    st.header("Algorithm Comparison")

    comparison = []

    for name, result in results.items():
        comparison.append({
            "Algorithm": name,
            **result["metrics"]
        })

    comparison_df = pd.DataFrame(comparison)

    st.dataframe(
        comparison_df,
        use_container_width=True,
        hide_index=True
    )

    chart_data = comparison_df.set_index("Algorithm")[
        "Memory Utilization"
    ]

    st.subheader("Memory Utilization Comparison")

    fig, ax = plt.subplots(figsize=(9, 4))
    chart_data.plot(kind="bar", ax=ax)
    ax.set_ylabel("Utilization (%)")
    ax.set_xlabel("Algorithm")
    ax.set_ylim(0, 100)
    ax.grid(axis="y", alpha=0.3)
    st.pyplot(fig)
    plt.close(fig)

    st.divider()
    st.header("Detailed Algorithm Results")

    tabs = st.tabs(list(results.keys()))

    for tab, (name, result) in zip(tabs, results.items()):

        with tab:

            allocation = result["allocation"]
            memory = result["memory"]
            metrics = result["metrics"]

            st.subheader(name)

            c1, c2, c3 = st.columns(3)

            c1.metric(
                "Allocated Processes",
                metrics["Successful Allocations"]
            )

            c2.metric(
                "Failed Processes",
                metrics["Failed Allocations"]
            )

            c3.metric(
                "Memory Utilization",
                f'{metrics["Memory Utilization"]}%'
            )

            allocation_data = []

            for i in range(len(processes)):
                block_number = allocation[i]

                allocation_data.append({
                    "Process": f"P{i + 1}",
                    "Process Size (KB)": processes[i],
                    "Allocated Block": (
                        f"Block {block_number + 1}"
                        if block_number != -1
                        else "Not Allocated"
                    )
                })

            st.subheader("Process Allocation Table")

            st.dataframe(
                pd.DataFrame(allocation_data),
                use_container_width=True,
                hide_index=True
            )

            st.subheader("Memory Block Status")

            memory_data = []

            for i in range(len(blocks)):
                memory_data.append({
                    "Block": f"Block {i + 1}",
                    "Original Size (KB)": blocks[i],
                    "Used Memory (KB)": blocks[i] - memory[i],
                    "Remaining Memory (KB)": memory[i]
                })

            st.dataframe(
                pd.DataFrame(memory_data),
                use_container_width=True,
                hide_index=True
            )

            fig, ax = plt.subplots(figsize=(9, 4))

            ax.barh(
                [f"Block {i + 1}" for i in range(len(blocks))],
                [blocks[i] - memory[i] for i in range(len(blocks))],
                label="Allocated"
            )

            ax.barh(
                [f"Block {i + 1}" for i in range(len(blocks))],
                memory,
                left=[blocks[i] - memory[i] for i in range(len(blocks))],
                label="Free"
            )

            ax.set_xlabel("Memory Size (KB)")
            ax.set_title(f"{name} Memory Allocation")
            ax.legend()

            st.pyplot(fig)
            plt.close(fig)

            st.subheader("Performance Metrics")

            metric_df = pd.DataFrame(
                list(metrics.items()),
                columns=["Metric", "Value"]
            )

            st.dataframe(
                metric_df,
                use_container_width=True,
                hide_index=True
            )

    st.divider()

    st.subheader("Simulation Summary")

    best_algorithm = max(
        results,
        key=lambda name: results[name]["metrics"]["Successful Allocations"]
    )

    st.success(
        f"Highest number of successful allocations: {best_algorithm}"
    )

else:

    st.info("Enter memory blocks and process sizes, then click Run Simulation.")

    st.subheader("Available Algorithms")

    c1, c2, c3 = st.columns(3)

    c1.markdown("### First Fit")
    c1.write("Allocates to the first suitable memory block.")

    c2.markdown("### Best Fit")
    c2.write("Allocates to the smallest suitable memory block.")

    c3.markdown("### Worst Fit")
    c3.write("Allocates to the largest suitable memory block.")
