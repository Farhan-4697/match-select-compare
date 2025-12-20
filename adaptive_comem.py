import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

def get_adaptive_simulation_data(num_records=400):
    print("Generating data")
    results = []
    for i in range(num_records):
        top1_score = np.random.uniform(0.5, 1.0)
        top2_score = np.random.uniform(0.0, top1_score - 0.05)
        
        confidence_gap = top1_score - top2_score        
        is_correct_matching = np.random.choice([True, False], p=[0.9, 0.1]) if confidence_gap > 0.4 else np.random.choice([True, False], p=[0.6, 0.4])        
        is_correct_selecting = np.random.choice([True, False], p=[0.95, 0.05])
        
        results.append({
            "id": i,
            "gap": confidence_gap,
            "phase1_correct": is_correct_matching,
            "phase2_correct": is_correct_selecting
        })
    return pd.DataFrame(results)

def run_adaptive_experiment(df):
    threshold_values = [0.1, 0.3, 0.5, 0.7, 0.9]
    experiment_data = []
    
    for theta in threshold_values:
        correct_count = 0
        phase2_calls = 0
        total_records = len(df)
        
        for _, row in df.iterrows():
            if row['gap'] > theta:
                final_correct = row['phase1_correct']
            else:
                final_correct = row['phase2_correct']
                phase2_calls += 1
            
            if final_correct:
                correct_count += 1
        
        accuracy = correct_count / total_records
        cost_saving = 1 - (phase2_calls / total_records)
        
        experiment_data.append({
            "Threshold": theta,
            "Accuracy": accuracy,
            "Phase2_Calls": phase2_calls,
            "Cost_Saving_Pct": cost_saving * 100
        })
        
    return pd.DataFrame(experiment_data)

if __name__ == "__main__":
    df_adaptive = get_adaptive_simulation_data(num_records=400)
    results_adaptive = run_adaptive_experiment(df_adaptive)
    
    print("\n--- ADAPTIVE EXPERIMENT RESULTS ---")
    print(results_adaptive)
    
    fig, ax1 = plt.subplots(figsize=(10, 6))
    color = 'tab:red'
    ax1.set_xlabel('Confidence Threshold (Theta)')
    ax1.set_ylabel('Accuracy', color=color)
    ax1.plot(results_adaptive['Threshold'], results_adaptive['Accuracy'], marker='o', color=color, label='Accuracy')
    ax1.tick_params(axis='y', labelcolor=color)
    ax1.grid(True)

    ax2 = ax1.twinx()  
    color = 'tab:blue'
    ax2.set_ylabel('Calls to Expensive Model (Selecting)', color=color)
    ax2.plot(results_adaptive['Threshold'], results_adaptive['Phase2_Calls'], marker='s', linestyle='--', color=color, label='LLM Calls')
    ax2.tick_params(axis='y', labelcolor=color)

    plt.title('Adaptive COMEM: Accuracy vs. Cost Trade-off')
    fig.tight_layout()
    plt.savefig('adaptive_comem_results.png')
    print("Graph saved as 'adaptive_comem_results.png'")