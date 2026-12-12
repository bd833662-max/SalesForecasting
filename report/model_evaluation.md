# Model Evaluation – SalesForecasting

## 1. Machine Learning Algorithm

The project uses Linear Regression to predict sales based on three input features:
- Day of Month
- Quantity
- Unit Price

## 2. Training and Testing

The dataset was divided into training and testing sets using train_test_split.

The training set was used to train the Linear Regression model, while the testing set was used to evaluate its performance.

## 3. Performance Metric

Mean Absolute Error (MAE) was used to evaluate the model.

The measured MAE was 154.71.

MAE represents the average absolute difference between actual sales values and predicted sales values. A lower MAE generally indicates better prediction performance.

## 4. Results and Limitations

The model was successfully trained and tested.

However, the dataset contains only 37 valid records. Therefore, the evaluation result should be considered preliminary. Using a larger dataset may improve the reliability of the evaluation and the model's predictions.
