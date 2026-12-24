# PonziGuard – Ethereum Smart Contract Risk Detection

An Ethereum smart contract risk detection prototype combining machine learning on EVM bytecode with blockchain transaction graph analysis.

## Features

- EVM bytecode parsing and opcode feature extraction.
- Random Forest classification with class-imbalance handling.
- Smart contract risk prediction with probability scores.
- Duplicate bytecode detection.
- Stratified 5-fold cross-validation.
- Feature importance analysis.
- Ethereum transaction graph extraction using Web3.py.
- Investor-transaction-contract visualization using NetworkX.
## System Architecture

```mermaid
flowchart TD
    A[Smart Contract Bytecode] --> B[Opcode Feature Extraction]
    B --> C[Random Forest Model]
    C --> D[Risk Prediction]

    E[Ethereum Transactions] --> F[Web3.py Data Extraction]
    F --> G[Transaction Graph]
    G --> H[Graph Feature Analysis]

```

The two pipelines are separate. The risk prediction uses bytecode only; the transaction graph is a visualisation demo on a local Ganache chain.

## Architecture

1. Smart contract bytecode is parsed.
2. 268 features are extracted (256 opcode frequencies and 12 counts).
3. A Random Forest classifier predicts potential Ponzi risk.
4. Separately, Web3.py scans local blockchain transactions.
5. NetworkX builds an investor-transaction-contract graph.

## Machine Learning Dataset

| Description | Count |
|---|---:|
| Usable contracts before deduplication | 1,401 |
| Unique contracts | 1,396 |
| Ponzi contracts | 91 |
| Non-Ponzi contracts | 1,305 |
| Duplicates removed | 5 |
| Invalid files skipped | 6 |

## Model Evaluation

Stratified 5-fold cross-validation was performed on 1,396 unique contracts (91 Ponzi and 1,305 Non-Ponzi).

### Model Comparison

| Model (5-fold CV) | Accuracy | Precision | Recall | F1 |
|---|---:|---:|---:|---:|
| Always Non-Ponzi | 93.48% | 0.00% | 0.00% | 0.00% |
| Logistic Regression | 96.35% | 67.73% | 85.73% | 75.54% |
| Random Forest | **98.14%** | **90.00%** | 80.06% | **84.57%** |

### Random Forest Confusion Matrix

| | Predicted Non-Ponzi | Predicted Ponzi |
|---|---:|---:|
| Actual Non-Ponzi | 1297 | 8 |
| Actual Ponzi | 18 | 73 |

Random Forest achieves the best overall accuracy, precision and F1-score among the evaluated models. Logistic Regression achieves higher Ponzi recall, identifying more Ponzi contracts but producing more false positives.

### Feature Importance

The Random Forest model uses 268 extracted features (256 opcode frequencies and 12 additional features). The most influential features include `opcode_54`, `opcode_55`, `opcode_fd`, `opcode_88` and `CALLVALUE`.

Feature importance scores indicate how much features contribute to model predictions; they do not establish causation.

### Sample Prediction

A test prediction on `TheGame.bin` from the Ponzi dataset produced:

- Prediction: PONZI
- Ponzi probability: 100.00%
- Risk status: HIGH

This is an illustrative sample, not an independent test of generalization.

The dataset is imbalanced, with only 91 Ponzi contracts. Results are exploratory and should not be interpreted as proof of real-world fraud detection performance.


## Transaction Graph

The local Ganache demonstration generated a graph containing:
- 3 investor nodes
- 3 transaction nodes
- 1 contract node
- 7 total nodes
- 6 edges

![Transaction Graph](results/transaction_graph.png)

## Technology Stack

Python, Solidity, Ethereum, Ganache, Web3.py, NumPy, Scikit-learn, NetworkX, Matplotlib and Joblib.

## Project Structure

- `detection/` – Feature extraction, model training, prediction and evaluation.
- `results/` – Trained model, graph data, metrics and visualizations.
- `build/` – Compiled Solidity contract artifacts.
- `InvestmentContract.sol` – Demonstration smart contract.
- `deploy.py` – Contract deployment.
- `interact.py` – Contract interaction.
- `multi_invest.py` – Multiple investor simulation.
- `runtime_data.py` – Blockchain runtime data.
- `live_graph.py` – Transaction graph built directly from the chain.
- `visualize_graph.py` – Graph visualization.

## Installation

Clone the repository:

    git clone https://github.com/ruchibairwa/ponziguard.git
    cd ponziguard

Create and activate a virtual environment:

    python3 -m venv venv
    source venv/bin/activate

Install dependencies:

    pip install -r requirements.txt

## Dataset Setup

The raw dataset is not included in this repository.

Place labeled bytecode files in:

    dataset/original/ponzi/
    dataset/original/non_ponzi/

Dataset provenance: https://github.com/PonziDetection/PonziGuard

## Usage

Train the model:

    python3 detection/train_model.py

Run cross-validation:

    python3 detection/evaluate_cv.py

Predict a contract:

    python3 detection/predict_contract.py path/to/contract.bin

Analyze feature importance:

    python3 detection/feature_importance.py

For blockchain analysis, start Ganache in a separate terminal, deploy the contract, execute interactions and extract transaction features:

    python3 deploy.py
    python3 multi_invest.py
    python3 detection/extract_features.py
    python3 visualize_graph.py
## Tests

    pip install pytest
    pytest test_features.py
## Limitations

- The dataset is relatively small and imbalanced.
- Ponzi recall varies across validation folds.
- Bytecode predictions are screening signals, not proof of fraud.
- Transaction graph analysis currently demonstrates a local Ganache workflow.
- The included Solidity contract is a demonstration contract, not an actual Ponzi implementation.
- This is an independent research-inspired prototype, not a complete reproduction of the original CRBG/GNN research pipeline.

## Research Reference

PonziGuard: Detecting Ponzi Schemes on Ethereum with Contract Runtime Behavior Graph (CRBG), ICSE 2024.

https://doi.org/10.1145/3597503.3623318

---

For academic and educational purposes only.
