# Student Depression Detection Project with Machine Learning
# This code uses Decision Tree algorithm
# License to https://www.kaggle.com/datasets/hopesb/student-depression-dataset

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier, plot_tree
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from sklearn.preprocessing import LabelEncoder

plt.rcParams['font.family'] = 'DejaVu Sans'
plt.rcParams['figure.figsize'] = (12, 8)
sns.set_style("whitegrid")

file_path = "Student Depression Dataset.csv"

try:
    df = pd.read_csv(file_path)
    print("✅ Dataset loaded successfully!")
    print(f"Number of rows: {df.shape[0]}")
    print(f"Number of columns: {df.shape[1]}")
    print("\n📊 Overview of data:")
    print(df.head())
    print("\n" + "="*60 + "\n")
except FileNotFoundError:
    print("❌ Error: File not found!")
    print("Please enter the correct file name on line 34.")
    exit()


# Data Preprocessing
print("Data Preprocessing")

# Display available columns
print("\nAvailable columns:")
print(df.columns.tolist())

# Check for missing data
print("\nMissing data:")
print(df.isnull().sum())

# Remove missing data (if any)
df = df.dropna()

# Keep a copy of original data for better visualizations
df_original = df.copy()

# Convert text variables to numeric
label_encoders = {}
for column in df.select_dtypes(include=['object']).columns:
    le = LabelEncoder()
    df[column] = le.fit_transform(df[column].astype(str))
    label_encoders[column] = le
    print(f"✓ Column '{column}' converted")

print("\n" + "="*60 + "\n")

# Feature and Target Selection
print("Feature Selection")

# We assume the last column is the target (depression detection)
# Change the column name if needed
target_column = df.columns[-1]  # Last column
print(f"Target column: {target_column}")

X = df.drop(columns=[target_column])  # Features
y = df[target_column]  # Target (has depression/doesn't have depression)

print(f"\nNumber of features: {X.shape[1]}")
print(f"Features: {X.columns.tolist()}")
print("\n" + "="*60 + "\n")

# Split Data into Train and Test
print("✂️ Step 4: Data Splitting")
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)
print(f"Training data: {X_train.shape[0]}")
print(f"Test data: {X_test.shape[0]}")
print("\n" + "="*60 + "\n")

# Build and Train Decision Tree Model
print("🌳 Training Decision Tree Model")

# Build model with depth limit for simplicity
model = DecisionTreeClassifier(
    max_depth=4,  # Maximum tree depth (for better readability)
    min_samples_split=20,  # Minimum samples for split
    random_state=42
)

# Train the model
model.fit(X_train, y_train)
print("✅ Model trained!")
print("\n" + "="*60 + "\n")

# Model Evaluation
print("Model Evaluation")

# Predict on test data
y_pred = model.predict(X_test)

# Calculate accuracy
accuracy = accuracy_score(y_test, y_pred)
print(f"✅ Model accuracy: {accuracy*100:.2f}%")

# Detailed report
print("\n📊 Detailed Report:")
print(classification_report(y_test, y_pred))
print("\n" + "="*60 + "\n")

# Charts and Visualization
print("📊 Step 7: Creating Charts")

# Decision Tree Chart
plt.figure(figsize=(30, 15))
plot_tree(
    model, 
    feature_names=X.columns,
    class_names=['No Depression', 'Depression'],
    filled=True,
    rounded=True,
    fontsize=12
)
plt.title("Decision Tree Visualization", fontsize=18, pad=20)
plt.tight_layout()
plt.savefig('decision_tree.png', dpi=600, bbox_inches='tight')
print("✅ Decision tree chart saved: decision_tree.png")
plt.show()

# Feature Importance Chart
plt.figure(figsize=(10, 6))
feature_importance = pd.DataFrame({
    'Feature': X.columns,
    'Importance': model.feature_importances_
}).sort_values('Importance', ascending=False)

sns.barplot(data=feature_importance, x='Importance', y='Feature', hue='Feature', palette='viridis', legend=False)
plt.title('Feature Importance', fontsize=14, pad=15)
plt.xlabel('Importance Score')
plt.ylabel('Features')
plt.tight_layout()
plt.savefig('feature_importance.png', dpi=300, bbox_inches='tight')
print("✅ Feature importance chart saved: feature_importance.png")
plt.show()

# Confusion Matrix
plt.figure(figsize=(8, 6))
cm = confusion_matrix(y_test, y_pred)
sns.heatmap(cm, annot=True, fmt='d', cmap='Blues', cbar=True)
plt.title('Confusion Matrix', fontsize=14, pad=15)
plt.ylabel('Actual')
plt.xlabel('Predicted')
plt.tight_layout()
plt.savefig('confusion_matrix.png', dpi=300, bbox_inches='tight')
print("✅ Confusion matrix saved: confusion_matrix.png")
plt.show()

#Class Distribution
plt.figure(figsize=(8, 6))
class_counts = y.value_counts()
plt.pie(class_counts, labels=['No Depression', 'Depression'], autopct='%1.1f%%', 
        colors=['#2ecc71', '#e74c3c'], startangle=90)
plt.title('Distribution of Classes', fontsize=14, pad=15)
plt.tight_layout()
plt.savefig('class_distribution.png', dpi=300, bbox_inches='tight')
print("✅ Class distribution chart saved: class_distribution.png")
plt.show()

print("\n" + "="*60 + "\n")

# ============================================
# Additional Visualizations and Tables
# ============================================
print("📊 Creating Additional Visualizations and Tables")

# 1. Correlation Matrix
print("\n1️⃣ Creating Correlation Matrix...")
plt.figure(figsize=(14, 10))
# Select only numeric columns for correlation
numeric_cols = df.select_dtypes(include=[np.number]).columns
correlation_matrix = df[numeric_cols].corr()
sns.heatmap(correlation_matrix, annot=True, fmt='.2f', cmap='coolwarm', 
            center=0, square=True, linewidths=1, cbar_kws={"shrink": 0.8})
plt.title('Correlation Matrix', fontsize=16, pad=20)
plt.tight_layout()
plt.savefig('correlation_matrix.png', dpi=300, bbox_inches='tight')
print("✅ Correlation matrix saved: correlation_matrix.png")
plt.show()

# 2. Age Distribution by Depression Status
print("\n2️⃣ Creating Age Distribution Chart...")
if 'Age' in df_original.columns:
    plt.figure(figsize=(12, 6))
    df_original['Depression_Label'] = df_original['Depression'].map({0: 'No Depression', 1: 'Depression'})
    sns.histplot(data=df_original, x='Age', hue='Depression_Label', bins=20, 
                 kde=True, palette=['#2ecc71', '#e74c3c'], alpha=0.7)
    plt.title('Age Distribution by Depression Status', fontsize=14, pad=15)
    plt.xlabel('Age')
    plt.ylabel('Count')
    plt.legend(title='Depression Status')
    plt.tight_layout()
    plt.savefig('age_distribution.png', dpi=300, bbox_inches='tight')
    print("✅ Age distribution chart saved: age_distribution.png")
    plt.show()

# 3. Depression by Gender (Bar Chart)
print("\n3️⃣ Creating Gender vs Depression Chart...")
if 'Gender' in df_original.columns:
    plt.figure(figsize=(10, 6))
    gender_depression = pd.crosstab(df_original['Gender'], df_original['Depression'])
    gender_depression.columns = ['No Depression', 'Depression']
    gender_depression.plot(kind='bar', stacked=False, color=['#2ecc71', '#e74c3c'], width=0.8)
    plt.title('Depression by Gender', fontsize=14, pad=15)
    plt.xlabel('Gender')
    plt.ylabel('Count')
    plt.xticks(rotation=45, ha='right')
    plt.legend(title='Depression Status')
    plt.tight_layout()
    plt.savefig('gender_depression.png', dpi=300, bbox_inches='tight')
    print("✅ Gender vs Depression chart saved: gender_depression.png")
    plt.show()

# 4. CGPA Distribution (Box Plot)
print("\n4️⃣ Creating CGPA Distribution Chart...")
if 'CGPA' in df_original.columns:
    plt.figure(figsize=(10, 6))
    df_original['Depression_Label'] = df_original['Depression'].map({0: 'No Depression', 1: 'Depression'})
    sns.boxplot(data=df_original, x='Depression_Label', y='CGPA', palette=['#2ecc71', '#e74c3c'])
    plt.title('CGPA Distribution by Depression Status', fontsize=14, pad=15)
    plt.xlabel('Depression Status')
    plt.ylabel('CGPA')
    plt.tight_layout()
    plt.savefig('cgpa_distribution.png', dpi=300, bbox_inches='tight')
    print("✅ CGPA distribution chart saved: cgpa_distribution.png")
    plt.show()

# 5. Summary Statistics Table
print("\n5️⃣ Creating Summary Statistics Table...")
if 'CGPA' in df_original.columns and 'Age' in df_original.columns:
    summary_stats = df_original[['Age', 'CGPA', 'Work/Study Hours', 'Sleep Duration']].describe()
    summary_stats.to_csv('summary_statistics.csv')
    print("✅ Summary statistics table saved: summary_statistics.csv")
    print("\nSummary Statistics:")
    print(summary_stats)

# 6. Depression by Academic Pressure
print("\n6️⃣ Creating Academic Pressure vs Depression Chart...")
if 'Academic Pressure' in df_original.columns:
    plt.figure(figsize=(12, 6))
    academic_depression = pd.crosstab(df_original['Academic Pressure'], df_original['Depression'])
    academic_depression.columns = ['No Depression', 'Depression']
    academic_depression.plot(kind='bar', stacked=True, color=['#2ecc71', '#e74c3c'], width=0.8)
    plt.title('Depression by Academic Pressure', fontsize=14, pad=15)
    plt.xlabel('Academic Pressure Level')
    plt.ylabel('Count')
    plt.xticks(rotation=45, ha='right')
    plt.legend(title='Depression Status')
    plt.tight_layout()
    plt.savefig('academic_pressure_depression.png', dpi=300, bbox_inches='tight')
    print("✅ Academic Pressure vs Depression chart saved: academic_pressure_depression.png")
    plt.show()

# 7. Sleep Duration vs Depression
print("\n7️⃣ Creating Sleep Duration Chart...")
if 'Sleep Duration' in df_original.columns:
    plt.figure(figsize=(12, 6))
    df_original['Depression_Label'] = df_original['Depression'].map({0: 'No Depression', 1: 'Depression'})
    sns.violinplot(data=df_original, x='Depression_Label', y='Sleep Duration', 
                   palette=['#2ecc71', '#e74c3c'], inner='box')
    plt.title('Sleep Duration by Depression Status', fontsize=14, pad=15)
    plt.xlabel('Depression Status')
    plt.ylabel('Sleep Duration (hours)')
    plt.tight_layout()
    plt.savefig('sleep_duration.png', dpi=300, bbox_inches='tight')
    print("✅ Sleep duration chart saved: sleep_duration.png")
    plt.show()

# 8. Count Table for Depression by Multiple Factors
print("\n8️⃣ Creating Count Tables...")
if 'Gender' in df_original.columns and 'Family History of Mental Illness' in df_original.columns:
    # Create a cross-tabulation table
    cross_tab = pd.crosstab([df_original['Gender'], df_original['Family History of Mental Illness']], 
                            df_original['Depression'], margins=True)
    cross_tab.columns = ['No Depression', 'Depression', 'Total']
    cross_tab.to_csv('depression_cross_tabulation.csv')
    print("✅ Cross-tabulation table saved: depression_cross_tabulation.csv")
    print("\nCross-tabulation (Gender × Family History × Depression):")
    print(cross_tab)

print("\n" + "="*60 + "\n")

# Prediction for New Data
print("🔮 Prediction for New Data")
print("\nYou can enter new data and the model will detect:")

# Example: a sample data
sample_data = X_test.iloc[0:1]  # A sample from test data
prediction = model.predict(sample_data)
probability = model.predict_proba(sample_data)

print("\n📋 Input data:")
print(sample_data)
print(f"\n Prediction: {'Has Depression' if prediction[0] == 1 else 'No Depression'}")
print(f"Probability: {probability[0][prediction[0]]*100:.2f}%")

print("\n" + "="*60)
print("✅ Project executed successfully!")
print("📁 Saved files:")
print("\n📊 Model Visualizations:")
print("   - decision_tree.png")
print("   - feature_importance.png")
print("   - confusion_matrix.png")
print("   - class_distribution.png")
print("\n📈 Additional Visualizations:")
print("   - correlation_matrix.png")
print("   - age_distribution.png")
print("   - gender_depression.png")
print("   - cgpa_distribution.png")
print("   - academic_pressure_depression.png")
print("   - sleep_duration.png")
print("\n📋 Tables:")
print("   - summary_statistics.csv")
print("   - depression_cross_tabulation.csv")
print("="*60)