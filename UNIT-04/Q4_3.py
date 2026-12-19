# Unit 4 - Q4.3

import numpy as np

# Create 120 random values
arr = np.random.randint(10, 100, 120)

# Reshape into 30 days and 4 stores
data = arr.reshape(30, 4)

print("30 x 4 Matrix:")
print(data)

# Weekly view
weekly = data.reshape(3, 10, 4)
print("\nWeekly View:")
print(weekly)

# Row-wise statistics
print("\nDaily Sum:", np.sum(data, axis=1))
print("Daily Mean:", np.mean(data, axis=1))
print("Daily Standard Deviation:", np.std(data, axis=1))

# Column-wise statistics
print("\nStore Sum:", np.sum(data, axis=0))
print("Store Mean:", np.mean(data, axis=0))
print("Store Maximum:", np.max(data, axis=0))
print("Highest Store Index:", np.argmax(np.sum(data, axis=0)))

# Slicing
print("\nFirst Week:")
print(weekly[0])

print("\nFirst Store:")
print(data[:, 0])

# Boolean indexing
limit = np.percentile(data, 90)
outliers = data[data > limit]
print("\n90th Percentile:", limit)
print("Outliers:", outliers)

# Broadcasting: percentage share
share = data / np.sum(data, axis=1, keepdims=True) * 100
print("\nPercentage Share:")
print(share)

# Replace invalid values using masked median
data = data.astype(float)
data[0, 0] = np.nan
median = np.nanmedian(data)
data = np.where(np.isnan(data), median, data)

print("\nAfter replacing invalid values:")
print(data)
