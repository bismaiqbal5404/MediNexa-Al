# MediNexa AI — Integrated Streamlit Application

## Included modules
- Patient Segmentation (existing K-Means model)
- Patient Priority (existing Decision Tree model)
- Heart Disease Prediction (new supplied Logistic Regression pipeline)
- Diabetes Prediction (supplied saved pipeline and custom preprocessing helper)
- Bed Occupancy & Resource Planning (supplied 1-, 3-, and 6-month forecast exports and historical occupancy data)
- Batch Analysis and About pages from the original project

## Run on Windows / VS Code (PowerShell)
1. Extract this ZIP.
2. Open the extracted `MediNexa_AI_Complete` folder in VS Code.
3. Open Terminal → New Terminal. Confirm the terminal is in the folder containing `app.py` and `requirements.txt`.
4. Create a virtual environment:
   `py -3.11 -m venv .venv`
5. Activate it:
   `.\.venv\Scripts\Activate.ps1`
   If PowerShell blocks scripts, run:
   `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass`
   Then activate again.
6. Install packages:
   `python -m pip install --upgrade pip`
   `pip install -r requirements.txt`
7. Start the app:
   `streamlit run app.py`

The browser should open automatically. If it does not, visit http://localhost:8501.

## Important
- Do not copy your old `.venv` into this project. A fresh environment is created by the commands above.
- Keep `models/`, `data/`, `utils/`, `pages/`, `medinexa_model_support.py`, and the root diabetes model file in place.
- Heart disease input fields use the exact feature names/order stored inside `heart_disease_model.joblib`. Categorical fields are exposed as raw dataset codes because the supplied bundle does not include a code dictionary.
- Bed occupancy uses the `live_forecast.csv` and historical exports provided in the uploaded bed occupancy ZIP. It is a forecast dashboard, not an interactive patient-level prediction model or a live hospital bed feed.
- The 40% diabetes probability threshold is a project demo setting, not a clinically validated cutoff.
- All predictions are academic model outputs, not diagnoses or emergency triage. A real patient should be assessed by qualified healthcare professionals.
