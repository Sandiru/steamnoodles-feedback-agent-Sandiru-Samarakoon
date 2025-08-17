import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime, timedelta
import os

def create_sentiment_plot(date_range_str: str, df: pd.DataFrame):
    """
    Generates a bar plot of daily sentiment counts for a given date range.

    This agent is responsible for all data-related tasks: parsing the date range,
    filtering the DataFrame, aggregating the data, and generating a visual plot.

    Args:
        date_range_str: A string specifying the date range (e.g., "last 7 days", 
                        "2024-06-01 to 2024-06-15").
        df: The pandas DataFrame containing the review data with 'timestamp' and 
            'sentiment' columns.
    """
    
    # --- Step 1: Parse the date range ---
    today = datetime.now().date()
    start_date, end_date = None, None
    
    if "last" in date_range_str:
        num_days = int(date_range_str.split()[1])
        start_date = today - timedelta(days=num_days - 1)
        end_date = today
    elif "to" in date_range_str:
        start_str, end_str = date_range_str.split(" to ")
        start_date = datetime.strptime(start_str.strip(), "%Y-%m-%d").date()
        end_date = datetime.strptime(end_str.strip(), "%Y-%m-%d").date()
    else:
        raise ValueError("Invalid date range format. Use 'last X days' or 'YYYY-MM-DD to YYYY-MM-DD'.")
        
    print(f"Generating plot for the date range: {start_date} to {end_date}")
        
    # --- Step 2: Filter and aggregate data ---
    df['date'] = pd.to_datetime(df['timestamp']).dt.date
    filtered_df = df[(df['date'] >= start_date) & (df['date'] <= end_date)].copy()
    
    if filtered_df.empty:
        print("No data available for the specified date range. Please try another range.")
        return
    
    sentiment_counts = filtered_df.groupby(['date', 'sentiment']).size().reset_index(name='count')
    sentiment_counts['date'] = pd.to_datetime(sentiment_counts['date'])
    
    # --- Step 3: Create the plot using Seaborn ---
    plt.style.use('seaborn-v0_8-whitegrid')
    plt.figure(figsize=(12, 7))
    sns.barplot(
        x='date', 
        y='count', 
        hue='sentiment', 
        data=sentiment_counts,
        palette={'positive': 'g', 'negative': 'r', 'neutral': 'gray'}
    )
    
    plt.title(f'Daily Sentiment Trends for SteamNoodles ({start_date} to {end_date})', fontsize=16)
    plt.xlabel('Date', fontsize=12)
    plt.ylabel('Number of Reviews', fontsize=12)
    plt.xticks(rotation=45)
    plt.tight_layout()
    
    # Save the plot to a file
    file_name = f"sentiment_plot_{start_date}_to_{end_date}.png"
    plt.savefig(file_name)
    print(f"Plot saved successfully as {file_name}")

if __name__ == "__main__":
    # Example usage for demonstration of this agent
    try:
        # Create a dummy DataFrame for demonstration purposes
        data = {
            'timestamp': pd.date_range(start='2024-06-01', periods=100, freq='D'),
            'sentiment': ['positive', 'negative', 'neutral', 'positive', 'negative'] * 20
        }
        reviews_df = pd.DataFrame(data)

        # Generate plots for different date ranges
        create_sentiment_plot("2024-06-01 to 2024-06-15", reviews_df)
        create_sentiment_plot("last 7 days", reviews_df)
    except Exception as e:
        print(f"An error occurred: {e}")
