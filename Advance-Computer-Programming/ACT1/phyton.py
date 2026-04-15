import numpy as np
import pandas as pd

"""import numpy as np

matrix = np.arange(9).reshape(3,3)

print(matrix)"""


"""import numpy as np

# Create a 5x5 identity matrix
identity = np.eye(5)

print(identity)"""

"""import numpy as np

x = np.eye(9)

print(x)"""

"""# Create 20 points between 0 and 1
x = np.linspace(1, 100, 15)
print(x)

"""

"""
# Start with floats
arr_floats = np.array([1.1, 2.7, 3.9])

# Convert to integers (this will truncate the decimals)
arr_ints = arr_floats.astype('i')

print(f"Original: {arr_floats} -> {arr_floats.dtype}")
print(f"Converted: {arr_ints} -> {arr_ints.dtype}") 
# Output: [1 2 3] -> int32"""

"""# A string array where each string is exactly 10 bytes long
names = np.array(['1.adawdadadw', 'adwdadasdawadwa'], dtype='S5')
print(names.dtype) # |S10
print(names)"""


"""savings = {
  "gab" : [30, 321, 31, 313, 331],
  "karel" : [1,12, 21, 21, 212]
}

x = pd.DataFrame(savings)
print(x)"""


"""x = np.random.rand(3)
print(x)"""

import pandas as pd

# 1. Create DataFrames with Custom Indices
data1 = {'Age': [25, 32], 'City': ['Manila', 'Lipa']}
df1 = pd.DataFrame(data1, index=['Person1', 'Person2'])

data2 = {'Age': [45, 21], 'City': ['Cebu', 'Davao']}
df2 = pd.DataFrame(data2, index=['Person3', 'Person4'])

# 2. Merge Data (Concatenate them vertically)
# We use ignore_index=False to keep our 'Person' labels
df = pd.concat([df1, df2])

# 3. Add a Column
# Adding professional roles to our 4 people
df['Job'] = ['Designer', 'Architect', 'Manager', 'Model']

# 4. Selecting with .loc (Label-Based)
# Grab everyone from Person1 to Person3
selection = df.loc["Person1":"Person3"]

# 5. Filtering Data (Boolean Indexing)
# Find everyone older than 30
seniors = df[df['Age'] > 30]

print("--- Full Combined DataFrame ---")
print(df)
print("\n--- Filtered (Age > 30) ---")
print(seniors)