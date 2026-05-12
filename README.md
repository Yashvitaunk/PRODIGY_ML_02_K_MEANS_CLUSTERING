## Objective

Create a K-Means clustering algorithm to group customers of a retail store based on their purchase history.

---

# Project Overview

This project uses the K-Means Clustering algorithm to segment customers based on:

- Annual Income
- Spending Score

The goal is to identify different customer groups for better business understanding and targeted marketing strategies.

---

# Technologies Used

| Technology | Purpose |
|---|---|
| Python | Programming Language |
| Pandas | Data Handling |
| Matplotlib | Data Visualization |
| Scikit-learn | Machine Learning |

---

# Dataset Information

| Feature | Description |
|---|---|
| CustomerID | Unique Customer ID |
| Gender | Male/Female |
| Age | Customer Age |
| Annual Income (k$) | Customer Annual Income |
| Spending Score (1-100) | Customer Spending Score |

Dataset Source:

https://www.kaggle.com/datasets/vjchoudhary7/customer-segmentation-tutorial-in-python/data

---

# Project Structure

```bash
PRODIGY_ML_02/
│
├── Mall_Customers.csv
├── customer_segmentation.py
├── requirements.txt
├── README.md
│
└── outputs/
    ├── elbow_method.png
    └── customer_segments.png
```

---

# Installation

## Clone the Repository

```bash
git clone https://github.com/your-username/PRODIGY_ML_02.git
```

## Navigate to Project Folder

```bash
cd PRODIGY_ML_02
```

## Install Required Libraries

```bash
pip install -r requirements.txt
```

---

# Run the Project

```bash
python customer_segmentation.py
```

---

# Machine Learning Workflow

| Step | Description |
|---|---|
| 1 | Load Dataset |
| 2 | Select Features |
| 3 | Apply Elbow Method |
| 4 | Train K-Means Model |
| 5 | Visualize Customer Segments |

---

# Elbow Method Output

The Elbow Method helps determine the optimal number of clusters.

<img src="outputs/elbow_method.png" width="700">

---

# Customer Segmentation Output

Visualization of customer groups formed using K-Means clustering.

<img src="outputs/customer_segments.png" width="700">

---

# Expected Customer Segments

| Cluster | Customer Type |
|---|---|
| Cluster 1 | Average Customers |
| Cluster 2 | High Income - High Spending |
| Cluster 3 | Low Income - High Spending |
| Cluster 4 | High Income - Low Spending |
| Cluster 5 | Low Income - Low Spending |

---

# Key Concepts Learned

- Unsupervised Machine Learning
- K-Means Clustering
- Elbow Method
- Data Visualization
- Customer Segmentation

---

# Output Files

| File Name | Description |
|---|---|
| elbow_method.png | Elbow Method Graph |
| customer_segments.png | Final Cluster Visualization |

---

# Author

Yashvi Taunk

---

# Clone the Repository

```bash
git clone https://github.com/your-username/PRODIGY_ML_02.git
```