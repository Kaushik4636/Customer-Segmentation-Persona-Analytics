import pandas as pd
import numpy as np
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
import os

def load_and_preprocess(filepath):
    """Load data and scale features for K-Means."""
    df = pd.read_csv(filepath)
    scaler = StandardScaler()
    # We scale only the RFM columns
    features = ['Recency', 'Frequency', 'Monetary']
    scaled_data = scaler.fit_transform(df[features])
    return df, scaled_data

def run_clustering(df, scaled_data, clusters=4):
    """Apply K-Means and assign cluster labels."""
    model = KMeans(n_clusters=clusters, init='k-means++', random_state=42)
    df['Cluster'] = model.fit_predict(scaled_data)
    return df

def get_persona_name(cluster_id):
    """Mapping IDs to human-readable personas."""
    mapping = {
        0: "Loyalists",
        1: "Hibernating",
        2: "New Arrivals",
        3: "At-Risk"
    }
    return mapping.get(cluster_id, "Other")

if __name__ == "__main__":
    # 1. Path setup
    input_path = '../outputs/final_segments.csv' # Using the CSV we generated earlier
    output_path = '../outputs/final_segmented_with_names.csv'

    if os.path.exists(input_path):
        # 2. Process
        dataframe, scaled_feats = load_and_preprocess(input_path)
        
        # 3. Cluster
        final_df = run_clustering(dataframe, scaled_feats)
        
        # 4. Add Persona Labels
        final_df['Persona'] = final_df['Cluster'].apply(get_persona_name)
        
        # 5. Save
        final_df.to_csv(output_path, index=False)
        print(f"Success! Final clustered data saved to: {output_path}")
    else:
        print("Error: Please run the Notebook first to generate the initial CSV.")