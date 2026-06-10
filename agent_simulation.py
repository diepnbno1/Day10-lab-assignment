from pathlib import Path

import pandas as pd


QUERY = "What is the best electronic product?"


def simulate_agent_response(query, data_path):
    """
    A simple RAG-like simulation.

    The agent intentionally trusts the CSV it receives. This makes the clean vs.
    garbage experiment visible: clean data gives a reasonable answer, while
    poisoned data can push the agent toward an absurd outlier.
    """
    try:
        df = pd.read_csv(data_path)
        required_columns = {"product", "price", "category"}
        missing = required_columns - set(df.columns)
        if missing:
            return f"Agent Error: Missing required columns: {sorted(missing)}"

        if "electronic" in query.lower():
            categories = df["category"].astype(str).str.lower().str.strip()
            subset = df[categories == "electronics"]
            if not subset.empty:
                best_deal = subset.loc[subset["price"].idxmax()]
                return (
                    "Agent: Based on my data, the best choice is "
                    f"{best_deal['product']} at ${best_deal['price']}."
                )
            return "Agent: Sorry, I don't see any electronics in my current knowledge base."

        return "Agent: I'm not sure how to answer that with the current data."

    except Exception as e:
        return f"Agent Error: I'm choking on the data! ({str(e)})"


def run_stress_test():
    scenarios = [
        ("CLEAN data", Path("processed_data.csv")),
        ("GARBAGE data", Path("garbage_data.csv")),
    ]
    for label, path in scenarios:
        print(f"Testing with {label}:")
        print(f"Data source: {path}")
        print(simulate_agent_response(QUERY, path))
        print()


if __name__ == "__main__":
    run_stress_test()
