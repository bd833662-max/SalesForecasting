# System Architecture – SalesForecasting

## 1. System Components

The SalesForecasting system consists of four main components:

1. PostgreSQL Database: Stores sales records and predicted sales values.
2. Python: Connects to the database and processes the sales data.
3. Machine Learning Model: Uses Linear Regression to predict sales.
4. Streamlit Interface: Allows users to enter data and view predictions.

## 2. Data Flow

1. Sales data is stored in PostgreSQL.
2. Python retrieves sales data using SQL queries.
3. The data is cleaned and preprocessed.
4. The Linear Regression model is trained using the processed data.
5. The user enters new sales information through Streamlit.
6. The model predicts the expected sales.
7. The prediction is saved back into PostgreSQL.
8. Streamlit displays the prediction to the user.

## 3. Architecture Diagram

```text
       User
        |
        v
  Streamlit Interface
        |
        v
   Python Application
        |
        v
  Machine Learning Model
   (Linear Regression)
        |
        v
  PostgreSQL Database
   |              |
 Sales Data   Predictions

 Communication
The application uses Python to communicate with PostgreSQL through SQL queries. Streamlit provides the user interfa
## 5. Architecture Type

The system uses a centralized architecture. PostgreSQL stores the data, while the Python application handles data processing and machine learning. Streamlit provides the user interface.
