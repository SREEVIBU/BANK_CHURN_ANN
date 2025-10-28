🧾 README — Customer Churn Prediction App

APP LINK :- https://bankchurnann-b2nufj8hsevorzupvp2myn.streamlit.app/

📌 Overview

The Customer Churn Prediction App predicts whether a bank customer is likely to churn (leave the bank) or stay based on their personal and account details.
It uses a trained Deep Learning (Keras Sequential) model to perform the prediction through an interactive Streamlit web interface.

🎯 Objective

To build a machine learning web app that can help financial institutions:

Identify customers likely to churn.

Understand key factors influencing customer retention.

Take proactive actions to reduce churn rate.

🧠 What Is Customer Churn?

Customer churn occurs when a customer stops using a company’s product or service.
In this project:

Exited = 1 → Customer has churned (left).

Exited = 0 → Customer has not churned (stayed).

📂 Project Structure
Churn_DL/
│
├── churn.ipynb           # Jupyter Notebook used for training the model
├── churn_model.pkl       # Saved deep learning model (Keras Sequential)
├── app.py                # Streamlit web application
├── README.md             # Project documentation (this file)
└── requirements.txt      # Python dependencies

⚙️ Features Used

The model predicts churn based on the following features:

Feature	Description
Geography	Country of the customer (France, Germany, Spain)
Gender	Male or Female
CreditScore	Credit score of the customer
Age	Customer’s age
Tenure	Years of association with the bank
Balance	Account balance
NumOfProducts	Number of products used
HasCrCard	Whether the customer has a credit card (1 = Yes, 0 = No)
IsActiveMember	Whether the customer is an active member (1 = Yes, 0 = No)
EstimatedSalary	Estimated yearly salary
🚀 How to Run the App
1️⃣ Install dependencies

Make sure you have Python installed (>=3.8). Then run:

pip install streamlit numpy tensorflow pickle-mixin

2️⃣ Run the Streamlit app

In your terminal, navigate to the project folder and run:

streamlit run app.py

3️⃣ Use the app

Enter customer details in the input fields.

Click 🔍 Predict Churn.

The model will output whether the customer is likely to churn or not likely to churn.

🧩 Model Information

Framework: TensorFlow / Keras

Model Type: Sequential Neural Network

Input Features: 10

Output: Binary (Churn = 1, Not Churn = 0)

Saved Model File: churn_model.pkl

🏁 Conclusion

This project demonstrates how deep learning can be integrated with Streamlit to provide an interactive business solution.
Predicting customer churn helps banks and businesses make data-driven decisions to enhance customer retention and reduce revenue loss."# BANK_CHURN_ANN" 
"# BANK_CHURN_ANN" 
