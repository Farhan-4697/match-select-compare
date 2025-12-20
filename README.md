# COMEM Simulation Code

## 1\. Installation

Run the following command to install the required libraries:

```bash
pip install pandas numpy matplotlib
```

## 2\. Explanation of Logic

### Adaptive COMEM (`adaptive_comem.py`)

**Thresholds ($\theta$):**
This script tests a list of confidence thresholds: `[0.1, 0.3, 0.5, 0.7, 0.9]`.

  * **What they do:** The threshold determines how "strict" the system is before trusting the first model (the cheap one).
  * **Low Threshold (e.g., 0.1):** The system trusts the cheap model easily. (High cost savings, lower accuracy).
  * **High Threshold (e.g., 0.9):** The system rarely trusts the cheap model and sends almost everything to the expensive model. (Low cost savings, max accuracy).

### Position Bias (`position_bias.py`)

**Voting Threshold:**
This script does not use a confidence threshold variable like the adaptive script. Instead, it uses a **Majority Vote** logic.

  * **Logic:** The code shuffles the list 3 times and gets 3 separate predictions.
  * **The Threshold:** To confirm a match, at least **2 out of 3** shuffles must identify the same record (Majority Rule). This "voting threshold" is what filters out the errors caused by bad positioning.