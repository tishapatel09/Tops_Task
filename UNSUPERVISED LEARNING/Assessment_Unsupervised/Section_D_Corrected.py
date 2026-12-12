
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
from sklearn.decomposition import PCA

np.random.seed(42)

df = pd.DataFrame({
    'monthly_orders': np.random.randint(1, 30, 180),
    'avg_spend': np.random.uniform(100, 1000, 180),
    'avg_rating': np.random.uniform(1, 5, 180)
})

X = df[['monthly_orders', 'avg_spend', 'avg_rating']]

scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

inertia = []

for k in range(2, 10):
    model = KMeans(n_clusters=k, random_state=42, n_init=10)
    model.fit(X_scaled)
    inertia.append(model.inertia_)

plt.figure(figsize=(8, 5))
plt.plot(range(2, 10), inertia, marker='o')
plt.xlabel('Number of Clusters')
plt.ylabel('Inertia')
plt.title('Elbow Method')
plt.xticks(range(2, 10))
plt.grid(True)
plt.show()

kmeans = KMeans(n_clusters=3, random_state=42, n_init=10)
df['Cluster'] = kmeans.fit_predict(X_scaled)

centroids = scaler.inverse_transform(kmeans.cluster_centers_)

print("Number of Customers in Each Cluster:")
print(df['Cluster'].value_counts().sort_index())

print("\nCluster Centroids:")
print(pd.DataFrame(
    centroids,
    columns=['monthly_orders', 'avg_spend', 'avg_rating']
).round(2))

pca = PCA(n_components=2)
pca_data = pca.fit_transform(X_scaled)

plt.figure(figsize=(8, 5))

for cluster in sorted(df['Cluster'].unique()):
    plt.scatter(
        pca_data[df['Cluster'] == cluster, 0],
        pca_data[df['Cluster'] == cluster, 1],
        label=f'Cluster {cluster}'
    )

plt.xlabel('PC1')
plt.ylabel('PC2')
plt.title('Customer Segmentation using PCA')
plt.legend()
plt.show()
