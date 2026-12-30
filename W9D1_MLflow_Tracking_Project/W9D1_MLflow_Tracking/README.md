# W9D1 — MLflow Tracking: Log DA Experiments

## Objective
Demonstrate experiment tracking by training two classification models and recording their parameters, evaluation metrics, trained models, and evaluation artifacts in MLflow.

## Dataset
The project uses scikit-learn's built-in Breast Cancer Wisconsin dataset. It has 30 numeric input features and a binary target. The dataset is loaded directly by the script, so no separate dataset download is needed.

## Models compared
- Logistic Regression (with StandardScaler; `C=1.0`, `max_iter=2000`)
- Random Forest (`n_estimators=150`, `max_depth=8`, balanced class weights)

Both models use the same stratified 80/20 train-test split and `random_state=42` for a fair comparison.

## Logged in MLflow
- **Parameters:** model type, model hyperparameters, dataset name, test size, random seed
- **Metrics:** accuracy, precision, recall, F1-score
- **Artifacts:** confusion matrix image, classification report, serialized MLflow model

Experiment name: `W9D1_Breast_Cancer_Classification`

## Setup (VS Code / Windows)

Open this folder in VS Code, then run the following in the integrated terminal:

```powershell
python -m venv .venv
.venv\Scripts\activate
python -m pip install --upgrade pip
pip install -r requirements.txt
```

If PowerShell blocks activation, use Command Prompt terminal and run:

```cmd
.venv\Scripts\activate.bat
```

## Run the experiments

```powershell
python src/train.py
```

The script prints each model's metrics and creates local MLflow tracking files in `mlruns/`. Evaluation artifacts are also saved in `artifacts/`.

## View and compare runs

In a second VS Code terminal, with the virtual environment activated:

```powershell
mlflow ui --backend-store-uri ./mlruns --host 127.0.0.1 --port 5000
```

Open http://127.0.0.1:5000 in your browser. Select the `W9D1_Breast_Cancer_Classification` experiment and compare the Logistic Regression and Random Forest runs by their parameters and metrics. Open each run to inspect artifacts and the logged model.

Stop the UI with `Ctrl+C`.

## Suggested documentation evidence
Capture screenshots of:
1. MLflow experiment showing both runs
2. Runs comparison with accuracy, precision, recall, and F1-score
3. One run's parameters and artifact list

Add screenshots to a `screenshots/` folder before submission if your internship LMS or mentor requests evidence.

## Git workflow

Create the requested feature branch (replace the name if your mentor specified a different format):

```bash
git switch -c feat/w9d1-swati
git add .
git commit -m "chore: initialize W9D1 MLflow tracking project"
git add src/train.py README.md requirements.txt .gitignore
git commit -m "feat: log DA model experiments with MLflow"
```

Push to your GitHub repository after adding your remote:

```bash
git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPOSITORY.git
git push -u origin feat/w9d1-swati
```

Do not commit the generated `mlruns/` folder or your virtual environment. They are ignored by `.gitignore`.

## What to explain in your viva
MLflow Tracking stores experiment run parameters, metrics, and artifacts so model runs can be reproduced and compared. An MLflow experiment groups runs for one modeling task. The UI makes it easy to compare the two classifiers and inspect their logged outputs. MLflow records results; it does not automatically create the A/B test or guarantee statistical significance.

## Completion checklist
- [ ] Install dependencies
- [ ] Run `src/train.py` successfully
- [ ] Open MLflow UI and compare both runs
- [ ] Capture requested evidence screenshots
- [ ] Review README and add your own observations
- [ ] Make at least 2 meaningful commits
- [ ] Push feature branch to GitHub
