## Section D: AI-Augmented Learning

### Step 1: Prompt Given to AI

''' Create a Python program to perform K-Means clustering on a food delivery customer dataset containing at least three numerical features: monthly_orders, avg_spend, and avg_rating.

The program should:
1. Apply K-Means clustering to the dataset.
2. Use the Elbow Method to find the optimal number of clusters and plot the inertia curve.
3. Print the number of customers in each cluster.
4. Display the cluster centroid values.
5. Use PCA to reduce the data to two dimensions and visualize the clusters with different colours, a legend, and PC1 and PC2 axis labels.
'''

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.cluster import KMeans
from sklearn.decomposition import PCA

np.random.seed(42)

df = pd.DataFrame({
    'monthly_orders': np.random.randint(1, 30, 180),
    'avg_spend': np.random.uniform(100, 1000, 180),
    'avg_rating': np.random.uniform(1, 5, 180)
})

X = df[['monthly_orders', 'avg_spend', 'avg_rating']]

inertia = []

for k in range(2, 10):
    model = KMeans(n_clusters=k)
    model.fit(X)
    inertia.append(model.inertia_)

plt.plot(range(2, 10), inertia, marker='o')
plt.xlabel('Number of Clusters')
plt.ylabel('Inertia')
plt.title('Elbow Method')
plt.show()

kmeans = KMeans(n_clusters=3)
df['Cluster'] = kmeans.fit_predict(X)

print(df['Cluster'].value_counts())
print(kmeans.cluster_centers_)

pca = PCA(n_components=2)
pca_data = pca.fit_transform(X)

plt.scatter(pca_data[:, 0], pca_data[:, 1], c=df['Cluster'])
plt.xlabel('PC1')
plt.ylabel('PC2')
plt.title('Customer Segmentation')
plt.show()
