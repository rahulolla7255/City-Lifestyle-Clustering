# 🏙️ City Lifestyle Clustering using Unsupervised Machine Learning

## 📌 Project Overview

This project uses **Unsupervised Machine Learning** to group cities with similar lifestyle characteristics. The clustering is performed using the **K-Means Clustering** algorithm, which identifies patterns in the data without requiring a target variable.

The project also includes a **Streamlit web application** that predicts the cluster of a city based on user-provided lifestyle and infrastructure features.

---

## 🎯 Objective

The objective of this project is to segment cities into different lifestyle groups based on factors such as:

* Population Density
* Average Income
* Internet Penetration
* Average Rent
* Air Quality Index
* Public Transport Score
* Happiness Score
* Green Space Ratio

These clusters help identify cities with similar living conditions and characteristics.

---

## 📂 Dataset Features

| Feature                | Description                       |
| ---------------------- | --------------------------------- |
| city_name              | Name of the city                  |
| country                | Country where the city is located |
| population_density     | Population per square kilometer   |
| avg_income             | Average income of residents       |
| internet_penetration   | Internet usage percentage         |
| avg_rent               | Average monthly rent              |
| air_quality_index      | Air pollution index               |
| public_transport_score | Public transportation rating      |
| happiness_score        | Happiness index                   |
| green_space_ratio      | Percentage of green area          |

---

## 🛠 Technologies Used

* Python
* Pandas
* NumPy
* Matplotlib
* Seaborn
* Scikit-learn
* Streamlit
* Pickle

---

## 📊 Exploratory Data Analysis (EDA)

The following analyses were performed:

* Data Cleaning
* Missing Value Check
* Duplicate Value Check
* Statistical Summary
* Histograms
* Boxplots
* Pairplots
* Correlation Heatmap

---

## ⚙️ Machine Learning Workflow

1. Data Loading
2. Data Preprocessing
3. Feature Selection
4. Label Encoding
5. Feature Scaling using StandardScaler
6. Elbow Method for Optimal Clusters
7. K-Means Clustering
8. Cluster Analysis
9. PCA Visualization
10. Model Saving
11. Streamlit Deployment

---

## 🤖 Machine Learning Algorithm

* K-Means Clustering

Additional techniques used:

* StandardScaler
* LabelEncoder
* PCA (Principal Component Analysis)

---

## 📁 Project Structure

```text
City-Lifestyle-Clustering/

│── kmeans_model.pkl
|── scaler.pkl
|── label_encoder.pkl
├── city_lifestyle_dataset.csv
├── clustered_cities.csv
├── app.py
├── requirements.txt
└── City_Lifestyle.ipynb
```

---

## ▶️ Installation

Clone the repository:

```bash
git clone <your-github-repository-link>
```

Move into the project folder:

```bash
cd City-Lifestyle-Clustering
```

Install the required libraries:

```bash
pip install -r requirements.txt
```

Run the Streamlit application:

```bash
streamlit run app.py
```

---

## 📸 Streamlit Application

The application allows users to:

* Enter city information
* Predict the city's lifestyle cluster
* Display the predicted cluster with its description

---

## 💾 Saved Models

The following files are saved after training:

* kmeans_model.pkl
* scaler.pkl
* label_encoder.pkl

---

## 📈 Results

The K-Means algorithm successfully grouped cities into clusters with similar characteristics. Cluster analysis helps identify patterns related to income, rent, happiness, transportation, air quality, and green space.

---

## 🚀 Future Improvements

* Support additional clustering algorithms such as Hierarchical Clustering and DBSCAN.
* Add interactive visualizations.
* Deploy the application on Streamlit Community Cloud.
* Integrate real-world city datasets.









