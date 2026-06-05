
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load Real-Time Data
real_time_data = pd.read_csv('real_time_transportation_data.csv')

# Load Historical Data
historical_data = pd.read_csv('historical_transportation_data.csv')

# Combine real-time and historical data
data = pd.concat([real_time_data, historical_data])

# Convert timestamps to datetime
data['timestamp'] = pd.to_datetime(data['timestamp'])

# Group data by month
monthly_data = data.groupby([data['timestamp'].dt.year, data['timestamp'].dt.month]).sum()

# Plotting ridership trends
plt.figure(figsize=(12, 6))
sns.lineplot(data=monthly_data, x=monthly_data.index, y='ridership', label='Ridership')
plt.title('Monthly Public Transportation Ridership Trends')
plt.xlabel('Month/Year')
plt.ylabel('Ridership')
plt.legend()
plt.savefig('ridership_trends.png')
plt.show()

# Example of predictive analytics
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression

# Prepare data for prediction
monthly_data['month'] = monthly_data.index.get_level_values(1)
X = monthly_data[['month']]
y = monthly_data['ridership']

# Split data into train and test sets
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Build and train the model
model = LinearRegression()
model.fit(X_train, y_train)

# Predict future ridership
future_months = pd.DataFrame({'month': [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12]})
future_predictions = model.predict(future_months)

# Print predictions
print("Future Ridership Predictions:", future_predictions)
