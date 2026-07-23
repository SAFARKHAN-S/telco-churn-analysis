import os
import pandas as pd
from sqlalchemy import create_engine
from urllib.parse import quote_plus
from scipy import stats
from db_config import DB_CONFIG

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUTPUTS_DIR =os.path.join(PROJECT_ROOT,'outputs')
cfg = DB_CONFIG
password_encoded = quote_plus(cfg['password'])
engine = create_engine (
    f"postgresql://{cfg['user']}:{password_encoded}@"
    f"{cfg['host']}:{cfg['port']}/{cfg['database']}"
)

df = pd.read_sql("SELECT * FROM telecom_churn",engine)
print("Shape:",df.shape)
print("\nColumns:",df.columns.tolist())
df.head()



print("\nData types:")
print(df.dtypes)

df["totalcharges"] = pd.to_numeric(df["totalcharges"], errors='coerce')
df.dropna(subset=["totalcharges"],inplace=True)
df["churn_binary"] = (df["churn"] == "Yes").astype(int)

print("\nAfter fix -shape:",df.shape)
print("\nChurn rate:",round(df["churn_binary"].mean() *100,2),"%")

print("\nNull Counts :")
print(df.isnull().sum()[df.isnull().sum() > 0])

print("\nChurn Value Counts :")
print(df["churn"].value_counts())

print("\nContract Types:")
print(df["contract"].value_counts())

print("\nInternet Service Types:")
print(df["internetservice"].value_counts())


import matplotlib.pyplot as plt
import seaborn as sns

fig,axes = plt.subplots(1,2, figsize=(12,4))
#Chart-1 - Churn counts
df['churn'].value_counts().plot(
    kind='bar', ax=axes[0], color = ['#1D9E75','#E24B4A'], edgecolor = 'none'
)
axes[0].set_title('Churn Distribution (n = 7,032)')
axes[0].set_xlabel('')
axes[0].set_xticklabels(['No Churn','Churned'],rotation=0)

#Chart-2 - tenure by churn

sns.boxplot(
    x='churn', y='tenure', data=df, ax=axes[1],
    hue='churn',
    palette={'No':'#1D9E75','Yes':'#E24B4A'},
    legend=False
)
axes[1].set_title('Tenure by Churn status')
axes[1].set_xlabel('')

plt.tight_layout()
plt.savefig(os.path.join(OUTPUTS_DIR,'01_churn_overview.png'),dpi=150)
plt.show()
print("Saved to outputs/")

fig, axes = plt.subplots(1,2, figsize=(12,4))
#Chart-1 - churn rate by products
contract_churn = df.groupby('contract')['churn_binary'].mean()*100
contract_churn.sort_values(ascending=False).plot(
    kind='bar', ax=axes[0], color='#3C3489', edgecolor = 'none'
)
axes[0].set_title('churn rate by contract %')
axes[0].set_xlabel('')
axes[0].set_xticklabels(axes[0].get_xticklabels(), rotation=150)
for i, v in enumerate(contract_churn.sort_values(ascending=False)):
    axes[0].text(i, v + 0.5, f"{v:.1f}%",ha='center', fontsize=11)
#Chart-2 - monthly charges distribution
sns.histplot(
    data=df, x='monthlycharges', hue='churn', multiple='stack',
    palette={'No':'#1D9E75','Yes':'#E24B4A'}, ax =axes[1],bins=30,alpha=0.7
)
axes[1].set_title('Monthly Charges by Churn Status')

plt.tight_layout()
plt.savefig(os.path.join(OUTPUTS_DIR,'02_contract_charges.png'),dpi=150)
plt.show()

#Chart-3 - Churn Heatmap - internet service x online security

pivot = df[df['internetservice'] != 'No'].pivot_table(
    values='churn_binary',
    index='internetservice',
    columns='onlinesecurity',
    aggfunc = 'mean'
)*100

plt.figure(figsize=(8,4))
sns.heatmap(
    pivot, annot=True, fmt='.1f', cmap='RdYlGn_r', linewidths=0.5, cbar_kws={'label':'Churn Rate %'}
)
plt.title('Churn Rate % by internet service x online security')
plt.tight_layout()
plt.savefig(os.path.join(OUTPUTS_DIR, '03_heatmap.png'), dpi=150)
plt.show()
# A/B Test - Month-to-month vs long-term contracts
group_a= df[df['contract']=='Month-to-month']['churn_binary']
group_b= df[df['contract'] != 'Month-to-month']['churn_binary']

t_stat, p_value = stats.ttest_ind(group_a, group_b)

print("="*45)
print("A/B Test: Contract type vs Churn")
print("="*45)

print(f"Group A Month-to-month :{group_a.mean()*100:.1f}% Churn (n={len(group_a)})")
print(f"Group B Long Term :{group_b.mean()*100:.1f} % Churn (n={len(group_b)})")

print(f"T-statistics: {t_stat:.3f}")
print(f"P-Value: {p_value:.6f}")

print()

if p_value < 0.05:
    print("RESULT: Statistically significant (p <0.05)")
    print("Month-to-month customers churn at a significally")
    print("higher rate. Reject the null hypothesis.")

else :
    print("RESULT: Not staistically significant (p > 0.05)")


# A/B Test visualization

fig, ax =plt.subplots(figsize=(7,4))
group = ['Month-to-month\n(Group A)','Long Term\n(Group B)']
rates = [group_a.mean()*100, group_b.mean()*100]
colors = ['#E24B4A', '#1D9E75']
bars = ax.bar(group, rates, color=colors, edgecolor='none', width=0.5)
for bar, rate in zip (bars,rates):
 ax.text(bar.get_x() + bar.get_width()/2,
            bar.get_height()+0.5,
            f'{rate:.1f}%', ha='center', fontsize=12, fontweight='bold')
ax.set_title(f'Churn Rate by contract\n(p-value={p_value:.2e}, Statistically significant)', fontsize=12)
ax.set_ylabel('Churn Rate (%)')
ax.set_ylim(0, 55)
ax.axhline(y=df['churn_binary'].mean()*100, color='grey', linestyle='--', alpha=0.5, label='Overall avg')
ax.legend()
plt.tight_layout()
plt.savefig(os.path.join(OUTPUTS_DIR, '04_ab_test.png') ,dpi=150)
plt.show()




