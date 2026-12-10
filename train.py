import os
import kagglehub
import pandas as pd
import numpy as np
import joblib
import xgboost as xgb
from sklearn.model_selection import train_test_split, GridSearchCV
from sklearn.metrics import classification_report, f1_score, accuracy_score

# مسیرها
DATA_DIR = 'data'
MODEL_DIR = 'models'
os.makedirs(DATA_DIR, exist_ok=True)
os.makedirs(MODEL_DIR, exist_ok=True)

print("🚀 1. Downloading Dataset...")
path = kagglehub.dataset_download("nphantawee/pump-sensor-data")
csv_file = [f for f in os.listdir(path) if f.endswith('.csv')][0]
df = pd.read_csv(os.path.join(path, csv_file))

print("🧹 2. Preprocessing Data...")
# تبدیل به Binary
df['is_abnormal'] = (df['machine_status'] != 'NORMAL').astype(int)
df = df.drop(columns=['timestamp', 'machine_status'])
df = df.fillna(df.median(numeric_only=True))

# فقط ۳ فیچر اصلی (بر اساس تحلیل قبلی در کگل)
MAIN_SENSORS = ['sensor_04', 'sensor_10', 'sensor_11']
X = df[MAIN_SENSORS]
y = df['is_abnormal']

# تقسیم داده‌ها
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)
scale_weight = np.sum(y_train == 0) / np.sum(y_train == 1)

print("🔍 3. Running GridSearchCV for Hyperparameter Tuning...")
param_grid = {
    'n_estimators': [100, 200, 300],
    'max_depth': [3, 5, 7],
    'learning_rate': [0.01, 0.05, 0.1],
    'subsample': [0.8, 0.9, 1.0]
}

base_model = xgb.XGBClassifier(
    scale_pos_weight=scale_weight, random_state=42, n_jobs=-1,
    objective='binary:logistic', eval_metric='auc'
)

grid_search = GridSearchCV(estimator=base_model, param_grid=param_grid, cv=3, scoring='f1', n_jobs=-1)
grid_search.fit(X_train, y_train)

best_model = grid_search.best_estimator_
print(f"🏆 Best Params: {grid_search.best_params_}")

# ارزیابی نهایی
y_pred = best_model.predict(X_test)
print(f"✅ Final Accuracy: {accuracy_score(y_test, y_pred) * 100:.2f}%")
print(f"✅ Final F1-Score: {f1_score(y_test, y_pred):.4f}")

# ذخیره مدل
model_path = os.path.join(MODEL_DIR, 'pump_model.joblib')
joblib.dump(best_model, model_path)
print(f"💾 Model saved to {model_path}")