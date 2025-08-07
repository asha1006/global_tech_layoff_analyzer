import matplotlib.pyplot as plt
import seaborn as sns

def plot_top_companies(df, top_n=10):
    top = df.groupby('company')['total_laid_off'].sum().nlargest(top_n)
    fig, ax = plt.subplots()
    top.plot(kind='barh', ax=ax, color='skyblue')
    ax.set_title(f"Top {top_n} Companies by Total Layoffs")
    ax.set_xlabel("Total Layoffs")
    return fig

def plot_layoffs_by_year(df):
    layoffs_by_year = df.groupby('year')['total_laid_off'].sum()
    fig, ax = plt.subplots()
    layoffs_by_year.plot(kind='bar', ax=ax, color='salmon')
    ax.set_title("Total Layoffs Per Year")
    ax.set_ylabel("Number of Layoffs")
    return fig

def plot_industry_impact(df):
    industry_sum = df.groupby('industry')['total_laid_off'].sum().nlargest(10)
    fig, ax = plt.subplots()
    industry_sum.plot(kind='barh', ax=ax, color='lightgreen')
    ax.set_title("Top Industries Affected by Layoffs")
    ax.set_xlabel("Total Layoffs")
    return fig
