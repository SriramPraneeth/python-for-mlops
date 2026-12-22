import pandas as pd

data = pd.read_csv('Titanic-Dataset.csv')
# print(data.head())
# print(data.shape)
# print(data.columns)
# print(data.isna().sum())
survival_rate_by_class = data.groupby('Pclass')['Survived'].mean()*100
print(f" Survival rate by class is \n{survival_rate_by_class.round(3)}")

average_age = data.groupby('Sex')['Age'].mean()
print(f" Average Age by sex is \n{average_age.round(2)}")
most_common_embarkation_port = data["Embarked"].value_counts().idxmax()
print(f"Most common embarkation port is \n{most_common_embarkation_port}")