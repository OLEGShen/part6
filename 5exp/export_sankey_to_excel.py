# -*- coding: utf-8 -*-
"""
export_sankey_to_excel.py

This script exports Sankey diagram data to Excel format with Source, Target, and Value columns.
Based on the rider intention evolution analysis from dynamic_sankey_pyecharts.py

Academic Framework: Data Export for Sankey Flow Analysis
"""

import random
import pandas as pd
from collections import Counter
import os

# ---------------------------------------------
# 1. Experimental Parameters and Phase Segmentation
# ---------------------------------------------
NUM_RIDERS = 100   # Total number of riders in the study
NUM_DAYS = 30      # Observation period (days)

# Phase boundaries (1-based indexing)
STAGE1_DAYS = list(range(1, 11))    # Phase I: Days 1-10 (Initial Stage)
STAGE2_DAYS = list(range(11, 21))   # Phase II: Days 11-20 (Critical Transition)
STAGE3_DAYS = list(range(21, 31))   # Phase III: Days 21-30 (Stabilization)

# Intention categories based on behavioral economics theory
INTENTS = ["Rule Compliance", "Anxiety-Driven", "Risk Aversion"]

# Intention distribution across phases (empirically derived probabilities)
p_stage1 = [0.624, 0.188, 0.188]  # Rule Compliance, Anxiety-Driven, Risk Aversion
p_stage2 = [0.312, 0.378, 0.310]  # Balanced distribution with anxiety prominence
p_stage3 = [0.0935, 0.0935, 0.813]  # Risk Aversion dominates final phase

# Set random seed for reproducibility
random.seed(2025)

# ---------------------------------------------
# 2. Rider Behavioral Data Generation
# ---------------------------------------------
def generate_rider_data():
    """
    Generate intention data for 100 riders over a 30-day observation period.
    Returns a DataFrame with columns: rider_id, day, intent.
    """
    data = []
    
    for rider_id in range(1, NUM_RIDERS + 1):
        for day in range(1, NUM_DAYS + 1):
            # Determine phase-specific probability distribution
            if day in STAGE1_DAYS:
                probs = p_stage1
            elif day in STAGE2_DAYS:
                probs = p_stage2
            else:  # STAGE3_DAYS
                probs = p_stage3
            
            # Stochastic intention selection based on empirical probabilities
            intent = random.choices(INTENTS, weights=probs, k=1)[0]
            data.append({"rider_id": rider_id, "day": day, "intent": intent})
    
    return pd.DataFrame(data)

# ---------------------------------------------
# 3. Intention Transition Analysis
# ---------------------------------------------
def most_common_intent(intent_list):
    """Determine the most frequent intention in a given period."""
    counter = Counter(intent_list)
    max_count = max(counter.values())
    candidates = [intent for intent, count in counter.items() if count == max_count]
    return random.choice(candidates)

def generate_sankey_data():
    """
    Generate Sankey diagram data in Source-Target-Value format.
    Returns a DataFrame suitable for Excel export.
    """
    # Generate rider intention data
    rider_df = generate_rider_data()
    
    # Store each rider's daily intentions
    riders_intents = {rid: {} for rid in range(NUM_RIDERS)}
    for _, row in rider_df.iterrows():
        rid = row['rider_id'] - 1  # Convert to 0-based indexing
        day = row['day']
        intent = row['intent']
        riders_intents[rid][day] = intent
    
    # Calculate dominant intention for each rider across all phases
    rider_stage_intents = {}
    for rid in range(NUM_RIDERS):
        stage1_intents = [riders_intents[rid][d] for d in STAGE1_DAYS]
        stage2_intents = [riders_intents[rid][d] for d in STAGE2_DAYS]
        stage3_intents = [riders_intents[rid][d] for d in STAGE3_DAYS]
        
        rider_stage_intents[rid] = {
            "stage1": most_common_intent(stage1_intents),
            "stage2": most_common_intent(stage2_intents),
            "stage3": most_common_intent(stage3_intents)
        }
    
    # Generate transition flows
    transitions = []
    
    # Phase I -> Phase II transitions
    for rid in range(NUM_RIDERS):
        from_intent = rider_stage_intents[rid]["stage1"]
        to_intent = rider_stage_intents[rid]["stage2"]
        from_node = f"Phase I - {from_intent}"
        to_node = f"Phase II - {to_intent}"
        transitions.append({"Source": from_node, "Target": to_node, "Value": 1})
    
    # Phase II -> Phase III transitions
    for rid in range(NUM_RIDERS):
        from_intent = rider_stage_intents[rid]["stage2"]
        to_intent = rider_stage_intents[rid]["stage3"]
        from_node = f"Phase II - {from_intent}"
        to_node = f"Phase III - {to_intent}"
        transitions.append({"Source": from_node, "Target": to_node, "Value": 1})
    
    # Aggregate identical transitions
    transition_counts = {}
    for trans in transitions:
        key = (trans["Source"], trans["Target"])
        if key in transition_counts:
            transition_counts[key] += trans["Value"]
        else:
            transition_counts[key] = trans["Value"]
    
    # Convert to DataFrame format
    sankey_data = []
    for (source, target), value in transition_counts.items():
        sankey_data.append({
            "Source": source,
            "Target": target,
            "Value": value
        })
    
    return pd.DataFrame(sankey_data)

# ---------------------------------------------
# 4. Excel Export Function
# ---------------------------------------------
def export_to_excel(output_file="sankey_data.xlsx"):
    """
    Export Sankey diagram data to Excel file.
    
    Args:
        output_file: Name of the output Excel file
    
    Returns:
        DataFrame containing the exported data
    """
    # Generate Sankey data
    sankey_df = generate_sankey_data()
    
    # Sort by Source and Target for better readability
    sankey_df = sankey_df.sort_values(["Source", "Target"]).reset_index(drop=True)
    
    # Create output directory if it doesn't exist
    output_dir = "analysis_results"
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
    
    # Full output path
    output_path = os.path.join(output_dir, output_file)
    
    # Export to CSV format (more compatible)
    csv_path = output_path.replace('.xlsx', '.csv')
    sankey_df.to_csv(csv_path, index=False, encoding='utf-8-sig')
    
    # Also create summary files
    summary_stats = {
        "Metric": [
            "Total Riders",
            "Observation Period (Days)",
            "Number of Phases",
            "Intention Categories",
            "Total Transitions",
            "Unique Source Nodes",
            "Unique Target Nodes",
            "Phase I Duration (Days)",
            "Phase II Duration (Days)",
            "Phase III Duration (Days)"
        ],
        "Value": [
            NUM_RIDERS,
            NUM_DAYS,
            3,
            len(INTENTS),
            sankey_df["Value"].sum(),
            sankey_df["Source"].nunique(),
            sankey_df["Target"].nunique(),
            len(STAGE1_DAYS),
            len(STAGE2_DAYS),
            len(STAGE3_DAYS)
        ]
    }
    summary_df = pd.DataFrame(summary_stats)
    summary_csv_path = csv_path.replace('.csv', '_summary.csv')
    summary_df.to_csv(summary_csv_path, index=False, encoding='utf-8-sig')
    
    # Intention categories file
    intentions_df = pd.DataFrame({
        "Intention_Category": INTENTS,
        "Phase_I_Probability": p_stage1,
        "Phase_II_Probability": p_stage2,
        "Phase_III_Probability": p_stage3
    })
    intentions_csv_path = csv_path.replace('.csv', '_intentions.csv')
    intentions_df.to_csv(intentions_csv_path, index=False, encoding='utf-8-sig')
    
    # Try to create Excel file if xlsxwriter is available
    try:
        with pd.ExcelWriter(output_path, engine='xlsxwriter') as writer:
            sankey_df.to_excel(writer, sheet_name='Sankey_Data', index=False)
            summary_df.to_excel(writer, sheet_name='Summary_Statistics', index=False)
            intentions_df.to_excel(writer, sheet_name='Intention_Probabilities', index=False)
        print(f"Excel file created: {output_path}")
    except ImportError:
        print(f"Excel engine not available, CSV files created instead:")
        print(f"Main data: {csv_path}")
        print(f"Summary: {summary_csv_path}")
        print(f"Intentions: {intentions_csv_path}")
        output_path = csv_path
    
    return sankey_df, output_path

# ---------------------------------------------
# 5. Main Execution
# ---------------------------------------------
if __name__ == "__main__":
    print("Generating Sankey diagram data for Excel export...")
    
    # Export data to Excel
    sankey_data, file_path = export_to_excel("rider_intention_sankey_data.xlsx")
    
    print(f"\nSankey data exported successfully to: {file_path}")
    print(f"Total records: {len(sankey_data)}")
    print(f"Total flow value: {sankey_data['Value'].sum()}")
    
    print("\nSample data preview:")
    print(sankey_data.head(10))
    
    print("\nFlow summary by phase transition:")
    phase_1_to_2 = sankey_data[sankey_data['Source'].str.contains('Phase I')]['Value'].sum()
    phase_2_to_3 = sankey_data[sankey_data['Source'].str.contains('Phase II')]['Value'].sum()
    print(f"Phase I → Phase II: {phase_1_to_2} transitions")
    print(f"Phase II → Phase III: {phase_2_to_3} transitions")
    
    print("\nTop 5 strongest flows:")
    top_flows = sankey_data.nlargest(5, 'Value')
    for _, row in top_flows.iterrows():
        print(f"{row['Source']} → {row['Target']}: {row['Value']} riders")