# ✈️ Airline Passenger Satisfaction Prediction

This project focuses on building a machine learning model to predict airline passenger satisfaction based on demographic information, flight details, and service ratings.  
The dataset was obtained from [Kaggle – Airline Passenger Satisfaction](https://www.kaggle.com/datasets/johndddddd/customer-satisfaction) and contains ~130,000 records.

---

## 📊 Dataset Description

The dataset includes the following features:

- **ID** – Passenger ID
- **Gender** – Male / Female
- **Age** – Passenger age
- **Customer Type** – Loyal / Disloyal customer
- **Type of Travel** – Business / Personal travel
- **Class** – Business / Eco / Eco Plus
- **Flight Distance** – Flight distance in miles
- **Departure Delay** – Departure delay in minutes
- **Arrival Delay** – Arrival delay in minutes
- **Arrival Time Convenience** – Passenger rating
- **Ease of Online Booking** – Passenger rating
- **Check-In Service** – Passenger rating
- **Online Boarding** – Passenger rating
- **Gate Location** – Passenger rating
- **On-Board Service** – Passenger rating
- **Seat Comfort** – Passenger rating
- **Legroom Service** – Passenger rating
- **Cleanliness** – Passenger rating
- **Food and Drink** – Passenger rating
- **In-Flight Service** – Passenger rating
- **In-Flight Wi-Fi Service** – Passenger rating
- **In-Flight Entertainment** – Passenger rating
- **Baggage Handling** – Passenger rating
- **Satisfaction** – Target variable (`Satisfied` or `Neutral or Dissatisfied`)

---

## 🧠 Project Goal

The goal is to predict passenger satisfaction (`Satisfied` vs. `Neutral or Dissatisfied`) using supervised machine learning algorithms.

---

## ⚙️ Technologies Used

- **Python 3**
- **Pandas** – data manipulation
- **NumPy** – numerical operations
- **Matplotlib, Seaborn** – data visualization
- **Scikit-learn** – machine learning models & evaluation
- **Joblib** – model persistence
- **Jupyter Notebook** – experimentation and analysis

---

## 🚀 Model Results

Several models were tested and compared:

- **Decision Tree Classifier** – Accuracy: **0.95**
- **Random Forest Classifier** – Accuracy: **0.96**
- **KNeighbors Classifier** – Accuracy: **0.75**
- **Logistic Regression** – Accuracy: **0.87**

When excluding voting columns, the Random Forest model achieved **0.76** accuracy.  
With voting columns included, the best model achieved **0.96** accuracy.

The final saved model (`.joblib`) is based on **Random Forest Classifier**.

---

## ▶️ How to Run

1. Clone the repository:

   ```bash
   git clone https://github.com/your-username/airline-satisfaction-prediction-ml.git
   cd airline-satisfaction-prediction-ml

   ```

2. Install dependencies:
   pip install -r requirements.txt
3. Run the example prediction script:
   python predict.py

## Model File

The trained model (`.joblib`) is **not included** in this repository because its size (~363 MB) exceeds GitHub's file size limit (100 MB).

However, you can easily **retrain and regenerate** the model by running the main notebook:

- Run [`AirlinePassengerSatisfaction.ipynb`](AirlinePassengerSatisfaction.ipynb) from start to finish.
- This will preprocess the dataset, train the models, and automatically create a new `.joblib` file with the best performing model.

Once the model is generated, you can use [`predict.py`](predict.py) to make predictions.  
By default, the code contains an example, but you can also modify it to test your own data.

## 📂 Project Structure

airline-satisfaction-prediction/
│
├── notebook.ipynb # Jupyter Notebook with full analysis and model training
│ ── model.joblib # Saved trained model
│ ── airline_passenger_satisfaction.csv # Dataset (or provide link in README)
├── predict.py # Example script for making predictions
├── requirements.txt # Project dependencies
└── README.md # Project description
