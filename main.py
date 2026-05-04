from src.analysis import (
    load_data,
    clean_data,
    plot_content_type,
    plot_top_countries,
    plot_yearly_trend,
    plot_top_ratings
)

if __name__ == "__main__":
    # 1. Load data
    df = load_data()

    # 2. Clean data
    df = clean_data(df)

    # 3. Plots
    plot_content_type(df)
    plot_top_countries(df)
    plot_yearly_trend(df)
    plot_top_ratings(df)

    print("\n🎉 Netflix Analysis Complete!")