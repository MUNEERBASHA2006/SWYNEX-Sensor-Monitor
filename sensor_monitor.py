
import pandas as pd
import os

# Select the input file
input_file = "practice-data.csv"

# Check whether the input file exists
if not os.path.exists(input_file):
    print("ERROR: Input file not found. Please check the file.")

else:
    # Read the sensor dataset
    data = pd.read_csv(input_file)

    # Validate sensor values
    if (data["value"] < 0).any():
        print("ERROR: Negative sensor value detected.")
    else:
        print("All sensor values are valid.")

    # Display sensor records
    print("\nSENSOR MONITOR DATA")
    print(data)

    # Display dataset information
    print("\nDATASET INFORMATION")
    print(data.info())

    # Display sensor types
    print("\nSENSOR TYPES:")
    print(data["sensor"].unique())

    # Display status values
    print("\nSTATUS VALUES:")
    print(data["status"].unique())

    # Create output file
    data.to_csv("sensor-monitor-output.csv", index=False)

    print("\nWorking output file created successfully!")
