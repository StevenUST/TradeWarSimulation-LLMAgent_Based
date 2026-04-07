import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report, precision_score, recall_score, f1_score

# 你的标签序列（16个窗口）
y = [1, 1, 1, 1, 0, 0, 1, 0, 1, 0, 0, 0, 0, 0, 0, 0]

p = 6  # 使用过去2期
y = [0] * p + y
X, y_target = [], []
for i in range(p, len(y)):
    X.append(y[i-p:i])      # [y_{t-2}, y_{t-1}]
    y_target.append(y[i])   # y_t

print(y_target)

X = np.array(X)
y_target = np.array(y_target)

# 拟合逻辑回归
model = LogisticRegression()
model.fit(X, y_target)

# 预测
preds = model.predict(X)
print(preds)
accuracy = (preds == y_target).mean()
precision = precision_score(y_target, preds)
recall = recall_score(y_target, preds)
f1 = f1_score(y_target, preds)

print(f"AR({p}) Logistic Regression Accuracy: {accuracy:.1%}")
print(f"Precision: {precision:.1%}")
print(f"Recall: {recall:.1%}")
print(f"F1-score: {f1:.1%}")