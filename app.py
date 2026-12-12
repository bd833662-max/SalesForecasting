import streamlit as st
import pandas as pd
import pickle
from database import get_connection

st.set_page_config(
    page_title="Sales Forecasting",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Sales Forecasting System")
st.write("Predict sales using Machine Learning and PostgreSQL.")

# Load model
try:
    with open("sales_model.pkl", "rb") as file:
        model = pickle.load(file)

    st.success("Machine Learning model loaded successfully!")

except Exception as e:
    st.error(f"Model loading error: {e}")
    st.stop()

# Enter Sale Information
st.subheader("Enter Sale Information")

day = st.number_input("Day of Month", 1, 31, 7)
quantity = st.number_input("Quantity", 1, 1000, 10)
unit_price = st.number_input("Unit Price", 0.01, 1000.0, 50.0)

if st.button("Predict Sales"):
    try:
        new_sale = pd.DataFrame([{
            "day": day,
            "quantity": quantity,
            "unit_price": unit_price
        }])

        prediction = max(0, float(model.predict(new_sale)[0]))

        st.success(f"Predicted Sales: {prediction:,.2f}")

        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute(
            "INSERT INTO predictions (predicted_sales) VALUES (%s)",
            (prediction,)
        )

        conn.commit()
        cursor.close()
        conn.close()

        st.success("Prediction saved to PostgreSQL!")

    except Exception as e:
        st.error(f"Prediction error: {e}")

# Sales History
st.divider()
st.subheader("Sales History")

try:
    conn = get_connection()

    sales = pd.read_sql(
        "SELECT * FROM sales ORDER BY sale_date",
        conn
    )

    conn.close()

    st.dataframe(sales, width="stretch")

    st.subheader("Sales Chart")

    chart_data = sales.copy()
    chart_data["sale_date"] = pd.to_datetime(chart_data["sale_date"])
    chart_data = chart_data.sort_values("sale_date")

    st.line_chart(
        chart_data.set_index("sale_date")["total_amount"]
    )

except Exception as e:
    st.error(f"Sales history error: {e}")

# Saved Predictions
st.divider()
st.subheader("Saved Predictions")

try:
    conn = get_connection()

    predictions = pd.read_sql(
        "SELECT * FROM predictions ORDER BY prediction_date DESC",
        conn
    )

    conn.close()

    st.dataframe(predictions, width="stretch")

except Exception as e:
    st.error(f"Predictions history error: {e}")

# Model Performance
st.divider()
st.subheader("Model Performance")

try:
    with open("model_metrics.pkl", "rb") as file:
        metrics = pickle.load(file)

    st.metric(
        "Mean Absolute Error (MAE)",
        f"{metrics['mae']:.2f}"
    )

    st.info(
        "MAE measures the average difference between actual "
        "and predicted sales. A lower value indicates better predictions."
    )

except Exception as e:
    st.warning(f"Could not load model metrics: {e}")