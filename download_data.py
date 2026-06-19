import pandas as pd
import os

# Create data directory if it doesn't exist
os.makedirs('data', exist_ok=True)

# Download dataset from source
url = 'https://raw.githubusercontent.com/datasciencedojo/datasets/master/titanic.csv'
df = pd.read_csv(url)
df.to_csv('data/titanic.csv', index=False)

print("✅ Data downloaded successfully!")
print(f"Number of rows: {len(df)}")