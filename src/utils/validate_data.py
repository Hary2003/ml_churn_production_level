from typing import Tuple, List
import pandas as pd

def validate_telco_data(df) -> Tuple[bool, List[str]]:
    print("🔍 Starting data validation...")

    failed = []

    # Fix data types (CRITICAL for Telco dataset)
    df["TotalCharges"] = pd.to_numeric(df["TotalCharges"], errors="coerce")

    required_columns = [
        "customerID", "gender", "Partner", "Dependents",
        "PhoneService", "InternetService", "Contract",
        "tenure", "MonthlyCharges", "TotalCharges"
    ]

    for col in required_columns:
        if col not in df.columns:
            failed.append(f"Missing column: {col}")

    if not df["gender"].isin(["Male", "Female"]).all():
        failed.append("Invalid gender values")

    if not df["Contract"].isin(["Month-to-month", "One year", "Two year"]).all():
        failed.append("Invalid contract values")

    if (df["tenure"] < 0).any():
        failed.append("Negative tenure")

    if (df["MonthlyCharges"] < 0).any():
        failed.append("Negative MonthlyCharges")

    if (df["TotalCharges"] < 0).any():
        failed.append("Negative TotalCharges")

    # Allow NaN in TotalCharges for new customers (tenure = 0)
    invalid_ratio = (df["TotalCharges"] < df["MonthlyCharges"]).mean()
    if invalid_ratio > 0.05:
        failed.append("TotalCharges < MonthlyCharges in >5% rows")

    if failed:
        print("❌ Data validation FAILED")
        return False, failed

    print("✅ Data validation PASSED")
    return True, []
