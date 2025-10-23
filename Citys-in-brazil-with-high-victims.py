import pandas as pd
import matplotlib.pyplot as plt
import matplotlib

matplotlib.use('TkAgg')
path_file= "industrial_accidents_in_brazil_from_news.csv"
df = pd.read_csv(path_file)

state_accident = df['estado'].value_counts()

gr = state_accident.plot(kind='bar', color='red')
plt.title('Most Industrial Accidents by States in Brazil')
plt.xlabel('States')
plt.ylabel('Accidents Number')
plt.xticks(rotation=45, ha='right', fontsize=9)

for i, v in enumerate(state_accident):
    gr.text(i, v+3, str(v), ha='center', va='top', fontsize=8)

max_deger = state_accident.max()
plt.ylim(0, max_deger * 1.2)
plt.tight_layout()
plt.show()
print("Chat Display End...")
