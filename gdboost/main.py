# Import necessary libraries
import numpy as np
from sklearn.ensemble import GradientBoostingRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error, r2_score
from preprocess import load_and_preprocess_data



root_dir = '../../../Finance/TBot/historical-data/data/15m'



for sym in ["SHIBUSDT", "PAXGUSDT", "QTUMUSDT", "SOLUSDT", "LUNAUSDT", "FILUSDT", "AVAXUSDT"]:


    try:

        # Load and preprocess the data
        X, Y, predict = load_and_preprocess_data('all', sym, root_dir)

        open_time = predict['read_open_time']
        close_time = predict['read_close_time']

        predict = predict.drop('read_close_time', axis=1)
        predict = predict.drop('read_open_time', axis=1)

        X = X.drop('read_close_time', axis=1)
        X = X.drop('read_open_time', axis=1)

        # Split the data into training and testing sets
        X_train, X_test, y_train, y_test = train_test_split(X, Y, test_size=0.2, random_state=42)


        # train_open_time = X_train['read_open_time']
        # train_close_time = X_train['read_close_time']

        # test_open_time = X_test['read_open_time']
        # test_close_time = X_test['read_close_time']

        # X_train = X_train.drop('read_close_time', axis=1)
        # X_train = X_train.drop('read_open_time', axis=1)

        # X_test = X_test.drop('read_close_time', axis=1)
        # X_test = X_test.drop('read_open_time', axis=1)




        # Define the Gradient Boosting model
        model = GradientBoostingRegressor(
            n_estimators=100,
            learning_rate=0.1,
            max_depth=3,
            random_state=42,
            alpha=0.1  # L2 regularization strength -> helps to resolve the overfit data
        )

        # # Train the model
        model.fit(X_train, y_train)
        # Evaluate the model on the test set
        y_pred = model.predict(X_test)
        mse = mean_squared_error(y_test, y_pred)
        r2 = r2_score(y_test, y_pred)

        print(f"Mean Squared Error: {mse:.2f}")
        print(f"R-squared: {r2:.2f}")

        input = predict
        actual_result = input['close']

        input = input.drop('close', axis=1)

        # # Use the trained model to make predictions
        # future_data = prepare_future_data()
        future_prices = model.predict(input)

        # print(future_prices, actual_result)


        input['read_open_time'] = open_time
        input['read_close_time'] = close_time      

        open = input['open']
        input = input.drop('open', axis=1)
        
        input['open'] = open
        input['close'] = actual_result
        input['predicted'] = future_prices

        input['profit'] = input['open'] < input['close']
        input['has_profit_predicted'] = input['open'] < input['predicted']
        input['pct_chg'] = ((input['close'] - input['open']) / input['open']) * 100
        input['pred_pct_chg'] = ((input['predicted'] - input['open']) / input['open']) * 100


        threshold_percent = 0
        for index, row in input.iterrows():
            if row['profit'] == False and row['has_profit_predicted'] == True and threshold_percent < row['pct_chg']:
                threshold_percent = row['pct_chg']

        print(f"+++++++++++++++++++++++++++++++ Threshold Percentage change required to consider prediction : {threshold_percent}")

        # input = input[input['pct_chg'] > threshold_percent]
        neg_predictions = input[input['profit'] == False]
        neg_predictions = neg_predictions[neg_predictions['has_profit_predicted'] == True]

        # input = input[input['open'] < input['close']]
        input.to_csv(f'./data/{sym}.csv')
        neg_predictions.to_csv(f"./data/{sym}_crosscheck.csv")
    except Exception as e:
        print(e)







# # Print the forecasted prices
# print("Forecasted Prices:")
# for i, price in enumerate(future_prices):
#     print(f"Day {i+1}: {price:.2f}")


# Initialize callback function
# from sklearn.model_selection import EarlyStopping
# early_stopping = EarlyStopping(monitor='val_loss', patience=5, min_delta=0.01)

# Train model with early stopping
# model.fit(X_train, y_train, callbacks=[early_stopping])
