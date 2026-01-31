import pandas as pd
import sqlite3

# Load datasets
users = pd.read_json("users.json")
orders = pd.read_csv("orders.csv")

conn = sqlite3.connect(":memory:")
with open("restaurants.sql") as f:
    conn.executescript(f.read())
restaurants = pd.read_sql("SELECT * FROM restaurants", conn)

# Merge datasets
orders = orders.drop('restaurant_name', axis=1)
df = orders.merge(users, on="user_id", how="left").merge(restaurants, on="restaurant_id", how="left")

print("Answers to Interview Questions:")
print()

# 1. City with highest total revenue from Gold members
q1 = df[df.membership == "Gold"].groupby("city")["total_amount"].sum().idxmax()
print(f"1. City with highest total revenue from Gold members: {q1}")

# 2. Cuisine with highest average order value
q2 = df.groupby("cuisine")["total_amount"].mean().idxmax()
print(f"2. Cuisine with highest average order value: {q2}")

# 3. Distinct users with total spend > 1000
q3 = df.groupby("user_id")["total_amount"].sum().gt(1000).sum()
print(f"3. Distinct users with total spend > 1000: {q3}")

# 4. Rating range with highest total revenue
q4 = df.assign(rating_range=pd.cut(df.rating, [3,3.5,4,4.5,5])).groupby("rating_range", observed=False)["total_amount"].sum().idxmax()
print(f"4. Rating range with highest total revenue: {q4}")

# 5. Gold city with highest average order value
q5 = df[df.membership=="Gold"].groupby("city")["total_amount"].mean().idxmax()
print(f"5. City with highest average order value among Gold members: {q5}")

# 6. Cuisine with lowest restaurant count but high revenue
q6 = df.groupby("cuisine").agg(
    restaurants=("restaurant_id","nunique"),
    revenue=("total_amount","sum")
).sort_values(["restaurants","revenue"], ascending=[True,False]).index[0]
print(f"6. Cuisine with lowest restaurant count but high revenue: {q6}")

# 7. % of orders placed by Gold members
q7 = round(100 * (df.membership=="Gold").mean())
print(f"7. Percentage of orders placed by Gold members: {q7}%")

# 8. Restaurant with highest AOV but <20 orders
q8 = df.groupby("restaurant_name").agg(
    orders=("order_id","count"),
    aov=("total_amount","mean")
).query("orders < 20").sort_values("aov", ascending=False).index[0]
print(f"8. Restaurant with highest AOV but <20 orders: {q8}")

# 9. Highest revenue combination (membership + cuisine)
q9 = df.groupby(["membership","cuisine"])["total_amount"].sum().idxmax()
print(f"9. Highest revenue combination (membership + cuisine): {q9}")

# 10. Quarter with highest revenue
df["order_date"] = pd.to_datetime(df.order_date, format='%d-%m-%Y')
q10 = df.assign(quarter=df.order_date.dt.to_period("Q")).groupby("quarter")["total_amount"].sum().idxmax()
print(f"10. Quarter with highest revenue: {q10}")

# 11. Total orders by Gold members
q11 = df[df.membership=="Gold"].shape[0]
print(f"11. Total orders by Gold members: {q11}")

# 12. Total revenue from Hyderabad
q12 = round(df[df.city=="Hyderabad"]["total_amount"].sum())
print(f"12. Total revenue from Hyderabad: {q12}")

# 13. Distinct users with at least one order
q13 = df["user_id"].nunique()
print(f"13. Distinct users with at least one order: {q13}")

# 14. Average order value for Gold members
q14 = round(df[df.membership=="Gold"]["total_amount"].mean(), 2)
print(f"14. Average order value for Gold members: {q14}")

# 15. Total revenue from Hyderabad
q15 = round(df[df.city=="Hyderabad"]["total_amount"].sum())
print(f"15. Total revenue from Hyderabad: {q15}")

# 16. Distinct users with at least one order
q16 = df["user_id"].nunique()
print(f"16. Distinct users with at least one order: {q16}")

# 17. Average order value for Gold members
q17 = round(df[df.membership=="Gold"]["total_amount"].mean(), 2)
print(f"17. Average order value for Gold members: {q17}")

# 18. Orders for restaurants with rating >= 4.5
q18 = df[df.rating >= 4.5].shape[0]
print(f"18. Orders for restaurants with rating >= 4.5: {q18}")

# 19. Orders in top revenue city among Gold members
top_city = df[df.membership=="Gold"].groupby("city")["total_amount"].sum().idxmax()
q19 = df[(df.membership=="Gold") & (df.city==top_city)].shape[0]
print(f"19. Orders in top revenue city among Gold members: {q19}")

# 20. Total number of rows in the final merged dataset
q20 = len(df)
print(f"20. Total number of rows in the final merged dataset: {q20}")