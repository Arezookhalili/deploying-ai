import pandas as pd

def check_model_drift(model_name):

    # Open monitoring data file
    df = pd.read_csv("data/model_metrics.csv")

    # Find the row for requested model
    model_row = df[df["Model"] == model_name]

    if model_row.empty:
        return f"Model {model_name} not found."

    psi = float(model_row["PSI"].values[0])

    if psi > 0.25:
        return (
            f"The {model_name} model shows PSI of {psi}, "
            "which exceeds the 0.25 stability threshold, "
            "indicating potential population drift."
        )
    else:
        return (
            f"The {model_name} model shows PSI of {psi}, "
            "which is within acceptable stability limits."
        )