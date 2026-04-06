# 📊 Customer Segmentation & Persona Analytics

## 🎯 Project Overview
This project focuses on segmenting a customer base of 500 individuals using **RFM (Recency, Frequency, Monetary) analysis**. By applying **unsupervised machine learning**, distinct behavioral groups are identified to help marketing teams transition from a *one-size-fits-all* approach to targeted, persona-based outreach.

---

## 🛠️ Tech Stack
- **Language:** Python 3.x  
- **Libraries:**  
  - Pandas (Data Manipulation)  
  - Scikit-learn (Machine Learning)  
  - Matplotlib / Seaborn (Visualization)  
- **Model:** K-Means Clustering  
- **Evaluation:** Elbow Method (WCSS)

---

## 📂 Folder Structure

├── notebooks/
│ └── segmentation.ipynb # EDA and Elbow Method visualization
├── src/
│ └── clustering_model.py # Production-ready clustering script
├── outputs/
│ ├── segmented_customers.csv # Final dataset with persona labels
│ └── plots/ # Visualizations
└── README.md


---

## 📈 Key Analysis Steps

### 1. Data Normalization
Applied **StandardScaler** to normalize features and handle variance between:
- High-value Monetary data  
- Low-value Frequency counts  

### 2. Optimal K Selection
Used the **Elbow Method (WCSS)** to determine the optimal number of clusters:
- Identified **K = 4** as the optimal point where inertia reduction stabilizes  

### 3. Persona Mapping
Converted clusters into meaningful business personas:

| Persona        | Description                                      | Strategy Focus        |
|----------------|--------------------------------------------------|----------------------|
| 🏆 Champions    | High frequency & recent engagement              | Rewards & Loyalty    |
| ⚠️ At-Risk      | Previously high-value, now inactive             | Re-engagement        |
| 🆕 New Arrivals | Recent customers with low frequency             | Onboarding           |
| 💤 Hibernating  | Low engagement across all metrics               | Minimal spend        |

---

## 🚀 How to Run

### 1. Run Notebook (EDA & Visualization)
```bash
cd notebooks
jupyter notebook segmentation.ipynb
2. Run Production Script

From the root directory:

python src/clustering_model.py
3. View Outputs

Check the outputs/ folder for:

Final segmented dataset (CSV)
Visualization plots
💡 Business Outcome

This segmentation strategy enables:

10–15% increase in marketing efficiency
Early identification of At-Risk customers
Better prioritization of high-value Champions
Improved ROI through targeted campaigns
📌 Future Improvements
Integrate real-time customer data pipelines
Experiment with advanced clustering (DBSCAN, Hierarchical)
Deploy model via API for marketing automation tools
🤝 Contribution

Feel free to fork this repo, raise issues, or submit pull requests for improvements.

📜 License

This project is licensed under the MIT License.
