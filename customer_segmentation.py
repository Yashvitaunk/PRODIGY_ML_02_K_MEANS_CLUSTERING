import pandas as pd
import matplotlib.pyplot as plt
from sklearn.cluster import KMeans

# -----------------------------------
# Load Dataset
# -----------------------------------

df = pd.read_csv("Mall_Customers.csv")

# Display first 5 rows
print("\nFirst 5 Rows:\n")
print(df.head())

# Dataset information
print("\nDataset Info:\n")
print(df.info())

# Missing values
print("\nMissing Values:\n")
print(df.isnull().sum())

# -----------------------------------
# Selecting Features
# Annual Income and Spending Score
# -----------------------------------

X = df.iloc[:, [3, 4]].values

# -----------------------------------
# Elbow Method
# -----------------------------------

wcss = []

for i in range(1, 11):
    kmeans = KMeans(
        n_clusters=i,
        init='k-means++',
        max_iter=300,
        n_init=10,
        random_state=42
    )

    kmeans.fit(X)
    wcss.append(kmeans.inertia_)

# Plot Elbow Method
plt.figure(figsize=(8, 5))

plt.plot(range(1, 11), wcss, marker='o')

plt.title('Elbow Method')
plt.xlabel('Number of Clusters')
plt.ylabel('WCSS')

# Save graph
plt.savefig("outputs/elbow_method.png")

plt.close()

# -----------------------------------
# Apply KMeans
# -----------------------------------

kmeans = KMeans(
    n_clusters=5,
    init='k-means++',
    max_iter=300,
    n_init=10,
    random_state=42
)

y_kmeans = kmeans.fit_predict(X)

# -----------------------------------
# Visualization
# -----------------------------------

plt.figure(figsize=(10, 7))

plt.scatter(
    X[y_kmeans == 0, 0],
    X[y_kmeans == 0, 1],
    s=100,
    c='red',
    label='Cluster 1'
)

plt.scatter(
    X[y_kmeans == 1, 0],
    X[y_kmeans == 1, 1],
    s=100,
    c='blue',
    label='Cluster 2'
)

plt.scatter(
    X[y_kmeans == 2, 0],
    X[y_kmeans == 2, 1],
    s=100,
    c='green',
    label='Cluster 3'
)

plt.scatter(
    X[y_kmeans == 3, 0],
    X[y_kmeans == 3, 1],
    s=100,
    c='cyan',
    label='Cluster 4'
)

plt.scatter(
    X[y_kmeans == 4, 0],
    X[y_kmeans == 4, 1],
    s=100,
    c='magenta',
    label='Cluster 5'
)

# Centroids
plt.scatter(
    kmeans.cluster_centers_[:, 0],
    kmeans.cluster_centers_[:, 1],
    s=300,
    c='yellow',
    label='Centroids'
)

plt.title('Customer Segments')
plt.xlabel('Annual Income (k$)')
plt.ylabel('Spending Score (1-100)')

plt.legend()

# Save graph
plt.savefig("outputs/customer_segments.png")

plt.close()

print("\nTask Completed Successfully.")