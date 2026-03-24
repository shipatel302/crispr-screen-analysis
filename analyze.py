import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv('hart2015_HCT116.csv')
print(f"\nLoaded {len(df):,} genes from Hart et al. (2015)")

# Essential genes have BF > 5 (strong evidence)
df['Essential'] = df['BF_hct116'] > 5
n_essential = df['Essential'].sum()

print(f"Essential genes (BF>5): {n_essential:,}")
print(f"Mean BF: {df['BF_hct116'].mean():.2f}")

print("\n" + "="*60)
print("TOP 10 ESSENTIAL GENES (Highest Bayes Factors)")
print("="*60)
top10 = df.nlargest(10, 'BF_hct116')[['Gene', 'BF_hct116']]
print(top10.to_string(index=False))

# Create figure
df_sorted = df.sort_values('BF_hct116', ascending=False).reset_index(drop=True)
df_sorted['rank'] = range(1, len(df_sorted)+1)

plt.figure(figsize=(12,6))
essential = df_sorted[df_sorted['Essential']]
non_essential = df_sorted[~df_sorted['Essential']]

plt.scatter(non_essential['rank'], non_essential['BF_hct116'], 
            c='gray', alpha=0.4, s=2, label='Non-essential')
plt.scatter(essential['rank'], essential['BF_hct116'], 
            c='red', alpha=0.7, s=4, label='Essential (BF>5)')

plt.axhline(y=0, color='black', linestyle='-', linewidth=1)
plt.axhline(y=5, color='red', linestyle='--', linewidth=1)
plt.xlabel('Gene Rank (sorted by Bayes Factor)', fontsize=12, fontweight='bold')
plt.ylabel('Bayes Factor', fontsize=12, fontweight='bold')
plt.title('Hart et al. (2015) CRISPR Screen - HCT 116 Cell Line', 
          fontsize=13, fontweight='bold')
plt.legend()
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig('hart2015_analysis.png', dpi=300, bbox_inches='tight')
print("\n✓ Saved: hart2015_analysis.png")

# Save essential genes
essential_genes = df[df['Essential']].sort_values('BF_hct116', ascending=False)
essential_genes.to_csv('essential_genes.csv', index=False)
print(f"✓ Saved: essential_genes.csv ({len(essential_genes)} genes)")

print("\n" + "="*60)
print("ANALYSIS COMPLETE!")
print("="*60)
