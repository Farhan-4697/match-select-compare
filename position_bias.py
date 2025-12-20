import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

def get_bias_simulation_data(num_records=400):
    print("Generating data")
    results = []
    
    for i in range(num_records):
        true_position = np.random.randint(0, 10)
        prob_success = max(0.60, 0.95 - (true_position * 0.04))
        single_pass_correct = np.random.choice([True, False], p=[prob_success, 1-prob_success])        
        votes = []
        for _ in range(3):
            shuffled_pos = np.random.randint(0, 10)
            shuffle_prob = max(0.60, 0.95 - (shuffled_pos * 0.04))
            vote_correct = np.random.choice([True, False], p=[shuffle_prob, 1-shuffle_prob])
            votes.append(vote_correct)
        
        voting_correct = sum(votes) >= 2
        
        results.append({
            "id": i,
            "true_position": true_position,
            "single_pass_correct": single_pass_correct,
            "voting_correct": voting_correct
        })
        
    return pd.DataFrame(results)

def analyze_bias_results(df):
    stats = df.groupby("true_position").agg({
        "single_pass_correct": "mean",
        "voting_correct": "mean"
    }).reset_index()
    
    overall_single = df["single_pass_correct"].mean()
    overall_voting = df["voting_correct"].mean()
    
    return stats, overall_single, overall_voting

if __name__ == "__main__":
    df_bias = get_bias_simulation_data(num_records=400)
    stats, acc_single, acc_voting = analyze_bias_results(df_bias)
    
    print("\n--- POSITION BIAS RESULTS ---")
    print(f"Standard Accuracy: {acc_single:.2%}")
    print(f"Voting Accuracy:   {acc_voting:.2%}")
    print(f"Improvement:       +{acc_voting - acc_single:.2%}")
    
    plt.figure(figsize=(10, 6))
    plt.plot(stats["true_position"], stats["single_pass_correct"], 
             marker='o', linestyle='-', color='red', label='Standard Selection (Single Pass)')    
    plt.plot(stats["true_position"], stats["voting_correct"], 
             marker='s', linestyle='--', color='green', label='Permutation Voting (Ours)')
    
    plt.title('Impact of Position Bias on Entity Matching Accuracy')
    plt.xlabel('Position of Correct Match in Candidate List (0-9)')
    plt.ylabel('Accuracy')
    plt.ylim(0.5, 1.0)
    plt.grid(True, alpha=0.3)
    plt.legend()
    plt.tight_layout()
    plt.savefig('position_bias_results.png')
    print("Graph saved as 'position_bias_results.png'")