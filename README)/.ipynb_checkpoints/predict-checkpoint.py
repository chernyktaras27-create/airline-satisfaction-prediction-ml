```python
import joblib
import numpy as np

# Load the saved model
trained_model = joblib.load('airline_passenger_satisfaction.joblib')

# Example input: 
test_inputs = {
 'Gender': [1, 0,1],
 'Age': [35, 25,38],
 'Customer Type': [0, 1,0],
 'Type of Travel': [0, 0,0],
 'Class': [1, 1,1],
 'Flight Distance': [1200, 600,800],
 'Departure Delay': [0, 5,6],
 'Arrival Delay': [0, 5, 5]
}

test_df = pd.DataFrame(test_inputs)
trained_model.predict(test_df)

#output
array(['Neutral or Dissatisfied', 'Neutral or Dissatisfied',
       'Neutral or Dissatisfied'], dtype=object)