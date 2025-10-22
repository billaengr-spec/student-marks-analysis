# Importing required libraries
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Sample student data
data = {
    'Name': ['Ali', 'Sara', 'Ahmed', 'Fatima', 'Usman', 'Ayesha'],
    'Math': [78, 85, 67, 90, 76, 88],
    'Science': [82, 79, 74, 95, 80, 85],
    'English': [75, 89, 68, 92, 73, 86]
}

# Creating DataFrame
df = pd.DataFrame(data)

# Calculating total and average marks
df['Total'] = df[['Math', 'Science', 'English']].sum(axis=1)
df['Average'] = df['Total'] / 3

# Displaying the DataFrame
print("📊 Student Marks Data:")
print(df)

# Finding topper
topper = df.loc[df['Total'].idxmax()]
print("\n🏆 Topper:")
print(f"{topper['Name']} with {topper['Total']} total marks!")

# Plotting average marks
plt.figure(figsize=(8,5))
plt.bar(df['Name'], df['Average'], color='skyblue')
plt.title('Average Marks of Students')
plt.xlabel('Students')
plt.ylabel('Average Marks')
plt.grid(True)
plt.show()