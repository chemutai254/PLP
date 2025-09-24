import streamlit

streamlit.title("COVID-19 Research Paper Analysis")
streamlit.write("This app analyzes a dataset of COVID-19 research papers (10% of original data used). The dataset contains information about research papers related to COVID-19, including their titles, publication years, sources, and more.")
streamlit.write("The analysis includes visualizations and insights about the distribution of papers over the years, sources, and frequently used words in titles.") 
streamlit.write("The dataset is sourced from Kaggle: https://www.kaggle.com/datasets/allen-institute-for-ai/CORD-19-research-challenge")
streamlit.write("Developed by Nancy Chemutai")
streamlit.write("Data Analysis and Visualizations:")
streamlit.write("""
1. Yearly publication trends
2. Distribution of papers by source
3. Most frequent words in titles
""")
streamlit.write("Key Insights:")
streamlit.write("""* Year 2021 recorded the highest number of COVID-19 research papers published with 13,641, followed by 2020, and 2022 respectively.
* Journals published on Int J Environ Res Public Health recorded the highest number with 790 journals, followed by PLoS One with 726, and Sci Rep with 413 respectively.
* The highest number of journals and articles were published in Medline; PMC, Medline; WHO, and Elsevier; Medline; PMC, PMC, and Elsevier; Medline; PMC; WHO.
* The most frequently used words include 19, covid, pandemic, sars, cov, patients, study, health, disease, and infection.
""")
streamlit.write("Visualizations:")
streamlit.image("papers_per_year.png", caption="Yearly Publication Trends")
streamlit.image("papers_by_source.png", caption="Distribution of Papers by Source")
streamlit.image("most_frequent_words.png", caption="Most Frequent Words in Titles")
streamlit.image("top_journals.png", caption="Top 10 Journals Publishing COVID-19 Research Papers")
streamlit.write("Note: The visualizations are based on the analysis of the dataset and provide insights into the trends and focus areas of COVID-19 research over the years.")  
streamlit.write("For more details, please refer to the analysis notebook.")
streamlit.write("Thank you for using the COVID-19 Research Paper Analysis app!")



# --- IGNORE ---
# streamlit.write("This section is for development purposes and will be ignored in the final app.")
# import pandas as pd
# import matplotlib.pyplot as plt
# import seaborn as sns
# from collections import Counter
# df_relevant = pd.read_csv('relevant_papers.csv')
# # Count papers by `publish_year`
# yearly_counts = df_relevant['publish_year'].value_counts().sort_index(ascending=False).head(10)
# plt.figure(figsize=(10, 6))
# sns.barplot(x=yearly_counts.index, y=yearly_counts.values, palette
# plt.title('Yearly Publication Trends')
# plt.xlabel('Year')
# plt.ylabel('Number of Papers')
# plt.savefig('yearly_publication_trends.png')
# plt.show();
# # Plot distribution of paper by source_x
# plt.figure(figsize=(10, 6))
# sns.countplot(y=df_relevant['source_x'], data=df_relevant, order=df_relevant['source_x'].value_counts().index)
# plt.title('Distribution of Papers by Source')
# plt.xlabel('Number of Papers')
# plt.ylabel('Source')
# plt.savefig('papers_by_source.png')
# plt.show();
# # Most frequent words in titles
# Combine all titles into a single string
# all_titles = ' '.join(df_relevant['title'].dropna().astype(str)).lower()
# Split the string into words
# words = all_titles.split()
# Count the frequency of each word
# word_counts = Counter(words)
# Create a DataFrame for the word counts
# word_freq = pd.DataFrame({'word': words, 'count': word_counts}).sort_values(by='count', ascending=False).head(15)
# Plot the top 15 most frequent words
# word_freq.plot(kind='bar', x='word', y='count', legend=False)
# plt.title('Top 15 Most Frequent Words in Titles')
# plt.xlabel('Words')
# plt.ylabel('Frequency')
# plt.savefig('frequent_words_in_titles.png', cmap='coolwarm')
# plt.show();
# --- IGNORE ---