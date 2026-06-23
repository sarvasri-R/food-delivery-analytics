import pandas as pd
import matplotlib.pyplot as plt

# ----------------------------
# Create Sample Dataset
# ----------------------------

data = {
    'Order_ID': [1,2,3,4,5,6,7,8,9,10],
    'Order_Time': ['12 PM','1 PM','8 PM','7 PM','12 PM','8 PM','6 PM','1 PM','8 PM','7 PM'],
    'Location': ['Chennai','Madurai','Chennai','Coimbatore','Madurai',
                 'Chennai','Trichy','Chennai','Madurai','Coimbatore'],
    'Food_Item': ['Biryani','Pizza','Burger','Biryani','Pizza',
                  'Biryani','Dosa','Burger','Pizza','Biryani'],
    'Amount': [250,300,180,250,300,250,120,180,300,250]
}

df = pd.DataFrame(data)

print("Original Dataset")
print(df)

# ----------------------------
# Data Cleaning
# ----------------------------

print("\nMissing Values Before Cleaning")
print(df.isnull().sum())

# Remove duplicates
df = df.drop_duplicates()

# Remove missing values
df = df.dropna()

print("\nCleaned Dataset")
print(df)

# ----------------------------
# Peak Order Times
# ----------------------------

peak_orders = df['Order_Time'].value_counts()

print("\nPeak Order Times")
print(peak_orders)

plt.figure(figsize=(6,4))
peak_orders.plot(kind='bar')
plt.title("Peak Order Times")
plt.xlabel("Time")
plt.ylabel("Orders")
plt.show()

# ----------------------------
# Most Popular Dishes
# ----------------------------

popular_food = df['Food_Item'].value_counts()

print("\nMost Popular Dishes")
print(popular_food)

plt.figure(figsize=(6,4))
popular_food.plot(kind='bar')
plt.title("Most Popular Dishes")
plt.xlabel("Food Item")
plt.ylabel("Orders")
plt.show()

# ----------------------------
# Location Analysis
# ----------------------------

location_orders = df['Location'].value_counts()

print("\nLocation Wise Orders")
print(location_orders)

plt.figure(figsize=(6,6))
location_orders.plot(
    kind='pie',
    autopct='%1.1f%%'
)
plt.title("Orders by Location")
plt.ylabel("")
plt.show()

# ----------------------------
# Business Insights Dashboard
# ----------------------------

print("\n===== BUSINESS INSIGHTS =====")
print("Peak Order Time :", peak_orders.idxmax())
print("Most Popular Dish :", popular_food.idxmax())
print("Top Location :", location_orders.idxmax())
