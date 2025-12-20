
# COMEM Enhancements: Adaptive Thresholding & Position Bias Mitigation

## Project Overview

This repository contains the simulation code for the research project **"Match, Compare and Select: An Investigation of LLM for Entity Matching"**.

[cite_start]The project investigates two algorithmic enhancements to the **COMEM (Compound Entity Matching)** framework proposed in recent literature[cite: 520, 528]. [cite_start]Due to the high cost and latency of commercial LLMs, this codebase utilizes **probabilistic simulation** to model the performance trade-offs of these enhancements on a dataset of $N=400$ record pairs[cite: 540, 557].

## Repository Contents

  * **`adaptive_comem.py`**: Simulation script for **Enhancement A**. [cite_start]It models a confidence-based gating mechanism to determine when to bypass the expensive "Selecting" phase, optimizing for cost efficiency[cite: 530, 542].
  * **`position_bias.py`**: Simulation script for **Enhancement B**. [cite_start]It models a "Permutation Voting" mechanism to mitigate the accuracy degradation caused by position bias in listwise selection[cite: 531, 550].
  * **`adaptive_comem_results.png`**: (Generated Output) Visualization of the trade-off between Accuracy and LLM Call Volume.
  * **`position_bias_results.png`**: (Generated Output) Visualization comparing standard single-pass accuracy vs. permutation voting accuracy across different positions.

## Prerequisites

To run these simulations, you need Python installed along with the following data science libraries:

```bash
pip install pandas numpy matplotlib
```

## Usage

### 1\. Run the Adaptive COMEM Simulation

This script tests the hypothesis that high-confidence matches from the preliminary phase can bypass the expensive second phase.

```bash
python adaptive_comem.py
```

**Output:**

  * Console: A table showing Accuracy vs. Cost Savings at thresholds $\theta = [0.1, 0.3, 0.5, 0.7, 0.9]$.
  * [cite_start]Graph: Saves `adaptive_comem_results.png` showing the "Pareto optimal" point (typically around $\theta=0.3$)[cite: 566].

### 2\. Run the Position Bias Simulation

This script tests the hypothesis that majority voting across shuffled candidate lists neutralizes position bias.

```bash
python position_bias.py
```

**Output:**

  * Console: Comparative accuracy metrics (Standard vs. Voting).
  * [cite_start]Graph: Saves `position_bias_results.png` showing the accuracy curve flattening when voting is applied[cite: 571].

## Methodology

### Adaptive Simulation Logic

  * [cite_start]**Gap Calculation**: Calculates the confidence gap $\delta$ between the top-1 and top-2 candidates[cite: 546].
  * **Thresholding**: If $\delta > \theta$, the system accepts the top candidate immediately (simulating a "cheap" local decision). [cite_start]Otherwise, it proceeds to the second phase (simulating an "expensive" global decision)[cite: 547].

### Position Bias Logic

  * [cite_start]**Decay Model**: Simulates a linear decay in accuracy as the true match's position increases (index 0 to 9), mirroring findings from the original COMEM paper[cite: 537, 551].
  * [cite_start]**Voting Model**: Shuffles the list 3 times and applies a majority vote to determine the final prediction[cite: 553, 554].

## Results

  * [cite_start]**Adaptive Strategy**: Simulation suggests \~60% cost reduction is possible with minimal accuracy loss at optimal thresholds[cite: 574].
  * [cite_start]**Voting Strategy**: Simulation suggests ensemble voting stabilizes reliability, improving accuracy for bottom-ranked matches[cite: 571, 575].

## Author

**Farhan Patel** *Topics in Data Management Project* *University of Western Ontario*