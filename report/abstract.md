# Abstract

The SalesForecasting project aims to develop a simple sales prediction system using machine learning and database integration.

The system uses PostgreSQL to store historical sales records and prediction results. Python is used to retrieve sales data directly from the database, preprocess the data, and train a Linear Regression model. Streamlit provides a user interface where users can enter sales information and view predicted sales.

The model uses day, quantity, and unit price as input features to estimate total sales. The application also saves prediction results back into the PostgreSQL database.

The model was evaluated using Mean Absolute Error (MAE). The measured MAE was approximately 154.71. However, the dataset currently contains only a small number of records, so this result should be interpreted with caution.
After preprocessing, 37 valid sales records were used.

The project demonstrates how a relational database can be integrated with a machine learning model to retrieve data, generate predictions, and store the results.

