import pandas as pd
import matplotlib.pyplot as plt

# Read the CSV file, skipping the initial metadata rows
df = pd.read_csv('API_SP.POP.TOTL_DS2_en_csv_v2_322655.csv', skiprows=4)

# Filter for the data of India
india_pop_df = df[df['Country Name'] == 'India']

# Transpose the DataFrame to get years as rows
india_pop_transposed = india_pop_df.T

# Clean the data by dropping metadata rows and renaming columns
india_pop_transposed = india_pop_transposed.drop(index=['Country Name', 'Country Code', 'Indicator Name', 'Indicator Code', 'Unnamed: 69'])
india_pop_transposed.columns = ['Population']
india_pop_transposed.index.name = 'Year'

# Convert the index to integer for plotting
india_pop_transposed.index = india_pop_transposed.index.astype(int)
india_pop_transposed['Population'] = pd.to_numeric(india_pop_transposed['Population'])

# Select the last 10 years of data
recent_years_df = india_pop_transposed.tail(10)

# Create the bar chart
plt.figure(figsize=(12, 7))
plt.bar(recent_years_df.index, recent_years_df['Population'], color='skyblue')
plt.title('India\'s Population Over the Last 10 Years', fontsize=16)
plt.xlabel('Year', fontsize=12)
plt.ylabel('Population', fontsize=12)
plt.xticks(rotation=45)
plt.grid(axis='y', linestyle='--')
plt.tight_layout()

# Display the plot
plt.show()

# If you want to save the plot, you can use the following code:
# plt.savefig('india_population_bar_chart.png')