import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

def load_data():
    df = pd.read_csv("data/netflix_titles.csv")
    print(f"✅ Data loaded: {df.shape[0]} rows, {df.shape[1]} columns")
    print(f"\n📊 Missing values:\n{df.isnull().sum()}")
    return df

def clean_data(df):
    df = df.copy()
    df.dropna(subset=['rating', 'country', 'date_added'], inplace=True)
    df['date_added'] = pd.to_datetime(df['date_added'].str.strip())
    df['year_added'] = df['date_added'].dt.year
    df['month_added'] = df['date_added'].dt.month
    print(f"✅ Data cleaned: {df.shape[0]} rows remaining")
    return df

def plot_content_type(df):
    plt.figure(figsize=(8, 5))
    df['type'].value_counts().plot(kind='bar', color=['steelblue', 'tomato'])
    plt.title('Movies vs TV Shows on Netflix')
    plt.xlabel('Type')
    plt.ylabel('Count')
    plt.tight_layout()
    plt.savefig('outputs/content_type.png')
    plt.show()
    print("✅ Content type plot saved!")

def plot_top_countries(df):
    top_countries = df['country'].str.split(',').explode().str.strip()
    top_countries = top_countries.value_counts().head(10)
    plt.figure(figsize=(12, 5))
    sns.barplot(x=top_countries.values, y=top_countries.index, palette='viridis')
    plt.title('Top 10 Countries Producing Netflix Content')
    plt.xlabel('Number of Titles')
    plt.tight_layout()
    plt.savefig('outputs/top_countries.png')
    plt.show()
    print("✅ Top countries plot saved!")

def plot_yearly_trend(df):
    yearly = df.groupby(['year_added', 'type']).size().unstack(fill_value=0)
    yearly.plot(kind='line', figsize=(12, 5), marker='o')
    plt.title('Netflix Content Added Per Year')
    plt.xlabel('Year')
    plt.ylabel('Number of Titles')
    plt.tight_layout()
    plt.savefig('outputs/yearly_trend.png')
    plt.show()
    print("✅ Yearly trend plot saved!")

def plot_top_ratings(df):
    plt.figure(figsize=(10, 5))
    df['rating'].value_counts().head(10).plot(kind='bar', color='coral')
    plt.title('Top 10 Content Ratings on Netflix')
    plt.xlabel('Rating')
    plt.ylabel('Count')
    plt.tight_layout()
    plt.savefig('outputs/ratings.png')
    plt.show()
    print("✅ Ratings plot saved!")