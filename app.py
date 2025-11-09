# 🌦️ Weather Data Analysis Project
import pandas as pd
import matplotlib
matplotlib.use('Agg')  # Use non-interactive backend
import matplotlib.pyplot as plt

# Step 1: Load the dataset
data = pd.read_csv("weather_data.csv")

# Step 2: Display first few rows
print("=== Weather Data Preview ===")
print(data.head())

# Step 3: Basic info
print("\n=== Data Info ===")
print(data.info())

# Step 4: Summary statistics
print("\n=== Summary Statistics ===")
print(data.describe())

# Step 5: Find hottest and coldest day
hottest_day = data.loc[data['Temperature'].idxmax()]
coldest_day = data.loc[data['Temperature'].idxmin()]

print("\n🔥 Hottest Day:")
print(hottest_day)
print("\n❄️ Coldest Day:")
print(coldest_day)

# Step 6: Average calculations
avg_temp = data['Temperature'].mean()
avg_humidity = data['Humidity'].mean()
avg_wind = data['WindSpeed'].mean()

print(f"\n🌡️ Average Temperature: {avg_temp:.2f}°C")
print(f"💧 Average Humidity: {avg_humidity:.2f}%")
print(f"🌬️ Average Wind Speed: {avg_wind:.2f} km/h")

# Step 7: Plot temperature trend
plt.figure(figsize=(8, 5))
plt.plot(data['Date'], data['Temperature'], marker='o')
plt.title("🌡️ Temperature Trend Over Time")
plt.xlabel("Date")
plt.ylabel("Temperature (°C)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig('temperature_trend.png')
print("\n✅ Temperature trend saved as 'temperature_trend.png'")
plt.close()


# Step 8: Plot humidity trend
plt.figure(figsize=(8, 5))
plt.bar(data['Date'], data['Humidity'], color='skyblue')
plt.title("💧 Humidity Levels Over Time")
plt.xlabel("Date")
plt.ylabel("Humidity (%)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig('humidity_trend.png')
print("\n✅ Humidity trend saved as 'humidity_trend.png'")
plt.close()


# Step 9: Correlation heatmap (optional)
print("\n=== Correlation Between Factors ===")
# Calculate correlation only for numeric columns
numeric_data = data.select_dtypes(include=['float64', 'int64'])
print(numeric_data.corr())

plt.figure(figsize=(6, 4))
correlation_matrix = numeric_data.corr()
plt.imshow(correlation_matrix, cmap='coolwarm', interpolation='none', aspect='auto', vmin=-1, vmax=1)
plt.colorbar(label='Correlation')
plt.xticks(range(len(correlation_matrix.columns)), correlation_matrix.columns, rotation=45)
plt.yticks(range(len(correlation_matrix.columns)), correlation_matrix.columns)
plt.title("📈 Weather Factors Correlation")
plt.tight_layout()
plt.savefig('correlation_heatmap.png')
print("\n✅ Correlation heatmap saved as 'correlation_heatmap.png'")
plt.close()
