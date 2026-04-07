import matplotlib.pyplot as plt
import numpy as np

def format_accuracy(acc):
    # 先格式化为3位小数
    formatted = f"{acc:.4f}"
    # 如果第三位是0，则显示2位
    if formatted.endswith('0'):
        return f"{acc:.3f}"
    elif formatted.endswith('00'):
        return f"{acc:.2f}"
    else:
        return formatted

# Data for the experiments
experiments = ['o3-mini', 'o4-mini', 'gpt-4o-mini', 'claude-3.5-haiku']
accuracy = [8/10, 6/10, 4/10, 6/10]

# Create bar chart
plt.figure(figsize=(10, 6))

# Plot bar chart
bars = plt.bar(experiments, accuracy, color=['#FF6B6B', '#4ECDC4', '#45B7D1', '#96CEB4'])

# Set chart title and labels
plt.title('Accuracy Comparison of Different LLM Configurations (Energy Policy Prediction)', fontsize=16, fontweight='bold')
plt.ylabel('Accuracy', fontsize=12)

# Set y-axis range
plt.ylim(0, 1.0)

# Display formatted accuracy values on top of each bar
for bar, acc in zip(bars, accuracy):
    height = bar.get_height()
    plt.text(bar.get_x() + bar.get_width()/2., height + 0.01,
             format_accuracy(acc), ha='center', va='bottom', fontsize=11)

# Add grid lines for better readability
plt.grid(axis='y', alpha=0.3, linestyle='--')

# Rotate x-axis labels if needed
plt.xticks(rotation=45)

# Adjust layout
plt.tight_layout()

# Show chart
plt.show()