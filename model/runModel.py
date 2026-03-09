# Load the Isolation Forest model
import time
import joblib
import sklearn
model = joblib.load('model/isolation_forest_modelV2.0.pkl')

import pandas as pd



# Assuming the model was trained on data with feature ranges approximately as follows:
# feature1: [1, 10], feature2: [1, 10]

# Create a dataframe with values that are significantly outside the expected ranges
# anomaly_data = {
#     'feature1': [100, -10, 50, 200, -50],  # Extreme values far outside the normal range
#     'feature2': [100, -10, 50, 200, -50]   # Extreme values far outside the normal range
# }
def tabahi():
    anomaly_data = {
    'Change in LAT': [0.114, 0.614, 1.0, 0.814, 0.914],  # Extreme values far outside the normal range
    'Change in LON': [0.248, -0.728, -2.0, 2.78, 0.00001],
    'Change in SOG': [0.1, 0.001, 1.0, 0.001, 2.08],
    'Change in COG': [0.1, 0.01, 1.20, 0.01, 2.308],
    'Change in Heading': [0.5,2.0,0.01,0.01,0.01]  # Extreme values far outside the normal range
    }

# Convert to a DataFrame
    anomaly_df = pd.DataFrame(anomaly_data)
    predictions = model.predict(anomaly_df)
    time.sleep(2)
    return True


# print("Predictions for the anomaly data:")
# print(predictions)  # Should return -1 for anomalies
# Make predictions on the anomaly data
# predictions = model.predict()

# print("Predictions for the anomaly data:")
# print(predictions)  # Should return -1 for anomalies
