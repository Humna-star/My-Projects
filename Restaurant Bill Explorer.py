import seaborn as sns
import matplotlib.pyplot as plt
df = sns.load_dataset('tips')
df = df.dropna()
print(df.head())
print(df.info())

sns.barplot(data=df, x='day', y='total_bill', hue='sex')
plt.xlabel('Day')
plt.ylabel('Average Bill Amount ($)')
plt.show()

sns.countplot(data=df, x='day', hue='sex')
plt.title('Number of Diners per Day by Gender')
plt.xlabel('Day')
plt.ylabel('Count')
plt.show()

sns.boxplot(data=df, x='day', y='total_bill', hue='sex')
plt.title('Spread of Total Bills per Day')
plt.xlabel('Day')
plt.ylabel('Total Bill Amount ($)')
plt.show()

sns.stripplot(data=df, x='day', y='total_bill', hue='sex', jitter=True)
plt.title('Every bill amout per day (Strip Plot)')
plt.xlabel('Day')
plt.ylabel('Total Bill Amount ($)')
plt.show()

sns.scatterplot(data=df, x='total_bill', y='tip', hue='sex')
plt.title('Every bill amount per day (Scatter Plot)')
plt.xlabel('Day')
plt.ylabel('Total Bill Amount ($)')
plt.show()


sns.jointplot(data=df, x='total_bill', y='tip')
plt.suptitle('Total Bill vs Tip', y=1.02)
plt.show()

sns.jointplot(data=df, x='total_bill', y='tip', kind='kde')
plt.suptitle('Total Bill vs Tip (KDE) -- Joint Plot', y=1.02)
plt.show()


sns.pairplot(df[['total_bill', 'tip', 'size']])
plt.suptitle('Pair Plot -- Bill, Tip, and Party Size', y=1.02)
plt.show()


sns.pointplot(data=df, x='day', y='total_bill', hue='sex')
plt.title('Average Bill Amount per Day by Gender ')
plt.xlabel('Day')
plt.ylabel('Average Bill Amount ($)')
plt.show()

sns.lmplot(data=df, x='total_bill', y='tip', hue='sex')
plt.title('Total Bill vs Tip -- Trend Line')
plt.show()

