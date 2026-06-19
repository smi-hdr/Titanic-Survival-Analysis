import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Set figure size
plt.rcParams['figure.figsize'] = (12, 6)

print("=" * 60)
print("🚢 Titanic Survival Data Analysis")
print("=" * 60)

# ==================== Load Data ====================
try:
    df = pd.read_csv('data/titanic.csv')
    print("\n✅ Data loaded successfully!")
except FileNotFoundError:
    print("\n❌ Error: File data/titanic.csv not found!")
    print("Please run: python download_data.py")
    exit()

# ==================== Basic Information ====================
print(f"\n📋 Dataset Information:")
print(f"   Number of rows: {len(df)}")
print(f"   Number of columns: {len(df.columns)}")

# ==================== Missing Data ====================
print(f"\n⚠️ Missing Data:")
missing = df.isnull().sum()
for col, count in missing[missing > 0].items():
    percentage = (count / len(df)) * 100
    print(f"   {col}: {count} ({percentage:.1f}%)")

# ==================== Survival Analysis ====================
print(f"\n📊 Overall Survival Rate:")
survival_count = df['Survived'].value_counts()
print(f"   Survived: {survival_count[1]}")
print(f"   Died: {survival_count[0]}")
survival_rate = (survival_count[1] / len(df)) * 100
print(f"   Survival Rate: {survival_rate:.1f}%")

# ==================== Gender Analysis ====================
print(f"\n👥 Survival by Gender:")
gender_survival = df.groupby('Sex')['Survived'].mean() * 100
for sex, rate in gender_survival.items():
    print(f"   {sex}: {rate:.1f}%")

# ==================== Class Analysis ====================
print(f"\n🎫 Survival by Passenger Class:")
class_survival = df.groupby('Pclass')['Survived'].mean() * 100
for pclass, rate in class_survival.items():
    print(f"   Class {pclass}: {rate:.1f}%")

# ==================== Age Statistics ====================
print(f"\n👶 Age Statistics:")
print(f"   Mean Age: {df['Age'].mean():.1f}")
print(f"   Median Age: {df['Age'].median():.1f}")
print(f"   Min Age: {df['Age'].min():.0f}")
print(f"   Max Age: {df['Age'].max():.0f}")

# ==================== Create Visualizations ====================
print("\n📈 Creating visualizations...")

# Chart 1: Survival by Gender
plt.figure(figsize=(10, 6))
gender_data = df.groupby('Sex')['Survived'].value_counts().unstack()
gender_data.plot(kind='bar', color=['#d62728', '#2ca02c'])
plt.title('Survival by Gender', fontsize=14, fontweight='bold')
plt.xlabel('Gender')
plt.ylabel('Count')
plt.xticks(rotation=0)
plt.legend(['Did Not Survive', 'Survived'])
plt.grid(axis='y', alpha=0.3)
plt.tight_layout()
plt.savefig('results/survival_by_gender.png', dpi=300, bbox_inches='tight')
print("   ✅ survival_by_gender.png")
plt.close()

# Chart 2: Survival by Class
plt.figure(figsize=(10, 6))
class_data = df.groupby('Pclass')['Survived'].value_counts().unstack()
class_data.plot(kind='bar', color=['#d62728', '#2ca02c'])
plt.title('Survival by Passenger Class', fontsize=14, fontweight='bold')
plt.xlabel('Class')
plt.ylabel('Count')
plt.xticks(rotation=0)
plt.legend(['Did Not Survive', 'Survived'])
plt.grid(axis='y', alpha=0.3)
plt.tight_layout()
plt.savefig('results/survival_by_class.png', dpi=300, bbox_inches='tight')
print("   ✅ survival_by_class.png")
plt.close()

# Chart 3: Age Distribution
plt.figure(figsize=(10, 6))
plt.hist(df['Age'].dropna(), bins=30, color='#1f77b4', edgecolor='black', alpha=0.7)
plt.title('Age Distribution of Passengers', fontsize=14, fontweight='bold')
plt.xlabel('Age (years)')
plt.ylabel('Count')
plt.grid(axis='y', alpha=0.3)
plt.tight_layout()
plt.savefig('results/age_distribution.png', dpi=300, bbox_inches='tight')
print("   ✅ age_distribution.png")
plt.close()

print("\n" + "=" * 60)
print("✅ Analysis completed successfully!")
print("=" * 60)