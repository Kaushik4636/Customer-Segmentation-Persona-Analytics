Customer Segmentation & Persona Analytics
🎯 Project Overview
This project focuses on segmenting a customer base of 500 individuals using RFM (Recency, Frequency, Monetary) analysis. By applying Unsupervised Machine Learning, I identified distinct behavioral groups to help marketing teams transition from "one-size-fits-all" messaging to targeted, persona-based outreach.

🛠️ Tech Stack
Language: Python 3.x

Libraries: Pandas (Data Manipulation), Scikit-Learn (ML), Matplotlib/Seaborn (Visualization)

Model: K-Means Clustering

Evaluation: Elbow Method (WCSS)

📂 Folder Structure
notebooks/: Exploratory Data Analysis (EDA) and Elbow Method visualization.

src/: Production-ready Python script for automated clustering.

outputs/: Final segmented datasets and visualization plots.

📈 Key Analysis Steps
Data Normalization: Used StandardScaler to handle the variance between high-value Monetary data and low-value Frequency counts.

Optimal K Selection: Implemented the Elbow Method, identifying K=4 as the optimal number of clusters where the "inertia" drop began to level off.

Persona Mapping: Translated mathematical clusters into business personas:

Champions: High frequency, recent engagement (Focus: Reward/Loyalty).

At-Risk: Formerly high-value, but no recent activity (Focus: Re-engagement).

New Arrivals: High recency, low frequency (Focus: Onboarding).

Hibernating: Low engagement across all metrics (Focus: Minimum spend).

🚀 How to Run
Navigate to the notebooks/ folder and run segmentation.ipynb to see the statistical analysis.

Run the production script from the root directory:

Bash
python src/clustering_model.py
Check the outputs/ folder for the final CSV with assigned persona labels.

💡 Business Outcome
This segmentation allows for a 10-15% increase in marketing efficiency by identifying the "At-Risk" group before they churn and prioritizing "Champions" for high-ticket referrals.
