
import numpy as np
import pandas as pd
from scipy.stats import skew
from sklearn.ensemble import RandomForestClassifier
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler

np.random.seed(42)

orders = pd.DataFrame({
    'order_value': np.random.uniform(100, 1000, 200),
    'delivery_distance_km': np.random.uniform(1, 20, 200),
    'restaurant_rating': np.random.uniform(1, 5, 200)
})

risk_score = (
    (orders['delivery_distance_km'] > 12).astype(int) +
    (orders['restaurant_rating'] < 3).astype(int) +
    (orders['order_value'] < 250).astype(int)
)

orders['cancelled'] = (risk_score >= 2).astype(int)

X = orders[['order_value', 'delivery_distance_km', 'restaurant_rating']]
y = orders['cancelled']

model = RandomForestClassifier(random_state=42)
model.fit(X, y)

customers = pd.DataFrame({
    'monthly_orders': np.random.randint(2, 30, 150),
    'avg_spend': np.random.uniform(100, 1000, 150),
    'avg_rating': np.random.uniform(1, 5, 150)
})

scaler = StandardScaler()
scaled_customers = scaler.fit_transform(customers)

kmeans = KMeans(n_clusters=3, random_state=42, n_init=10)
customers['Cluster'] = kmeans.fit_predict(scaled_customers)

def statistical_summary():
    print("\nSTATISTICAL SUMMARY")

    for column in ['order_value', 'delivery_distance_km']:
        mean = orders[column].mean()
        median = orders[column].median()
        std = orders[column].std()
        skewness = skew(orders[column])

        print(f"\n{column}")
        print(f"Mean: {mean:.2f}")
        print(f"Median: {median:.2f}")
        print(f"Standard Deviation: {std:.2f}")

        if skewness > 0.5:
            print("Distribution is right-skewed.")
        elif skewness < -0.5:
            print("Distribution is left-skewed.")
        else:
            print("Distribution is approximately symmetrical.")

def predict_cancellation():
    try:
        order_value = float(input("Enter order value: "))
        distance = float(input("Enter delivery distance in km: "))
        rating = float(input("Enter restaurant rating (1-5): "))

        if order_value <= 0 or order_value > 10000:
            print("Invalid order value. Enter a value between 0 and 10000.")
            return

        if distance <= 0 or distance > 100:
            print("Invalid distance. Enter a value between 0 and 100 km.")
            return

        if rating < 1 or rating > 5:
            print("Invalid rating. Enter a rating between 1 and 5.")
            return

        new_order = pd.DataFrame(
            [[order_value, distance, rating]],
            columns=['order_value', 'delivery_distance_km', 'restaurant_rating']
        )

        prediction = model.predict(new_order)[0]
        probability = model.predict_proba(new_order)[0][1]

        if prediction == 1:
            print("\nResult: High Cancellation Risk")
        else:
            print("\nResult: Low Cancellation Risk")

        print(f"Cancellation Probability: {probability * 100:.2f}%")

    except ValueError:
        print("Invalid input. Please enter numeric values.")

def customer_segmentation():
    print("\nCUSTOMER SEGMENTATION")

    print("\nNumber of Customers in Each Cluster:")
    print(customers['Cluster'].value_counts().sort_index())

    centroids = scaler.inverse_transform(kmeans.cluster_centers_)

    centroid_df = pd.DataFrame(
        centroids,
        columns=['monthly_orders', 'avg_spend', 'avg_rating']
    )

    print("\nCluster Centroids:")
    print(centroid_df.round(2))

while True:
    print("FOOD DELIVERY CUSTOMER INTELLIGENCE SYSTEM")
    print("1. View Statistical Summary")
    print("2. Predict Cancellation Risk for a New Order")
    print("3. Run Customer Segmentation")
    print("4. Exit")

    choice = input("\nEnter your choice (1-4): ")

    if choice == '1':
        statistical_summary()
    elif choice == '2':
        predict_cancellation()
    elif choice == '3':
        customer_segmentation()
    elif choice == '4':
        print("Thank you for using the system!")
        break
    else:
        print("Invalid choice. Please select between 1 and 4.")
