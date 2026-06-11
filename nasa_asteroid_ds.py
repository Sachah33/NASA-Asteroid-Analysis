"""
MAMAN 15 - PYTHON
NAME: Sacha HADJADJ
T.Z: 329604441

"""

import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# Constants
FILE_PATH = "nasa.csv"


def load_data(file_name):
    """
    Loads asteroid data from a CSV file with error handling.

    Args:
        file_name (str): The name/path of the CSV file.
    Returns:
        pd.DataFrame: The loaded data, or None if an error occurs.
    """
    try:
        df = pd.read_csv(file_name)
        return df
    except FileNotFoundError:
        print(f"Error: The file '{file_name}' was not found.")
    except Exception as e:
        print(f"An error occurred while loading data: {e}")
    return None


def mask_data(df):
    """
    Filters asteroids with a Close Approach Date from the year 2000.
    """
    df['Close Approach Date'] = pd.to_datetime(df['Close Approach Date'])
    filtered_df = df[df['Close Approach Date'].dt.year >= 2000].copy()
    return filtered_df


def data_details(df):
    """
    Removes specific columns and returns row/column counts and headers.
    """
    cols_to_remove = ['Neo Reference ID', 'Orbiting Body', 'Equinox']
    df.drop(columns=cols_to_remove, inplace=True, errors='ignore')

    # Returns (rows, columns, [headers])
    return (df.shape[0], df.shape[1], list(df.columns))


def max_absolute_magnitude(df):
    """
    Returns the name and value of the asteroid with max Absolute Magnitude.
    """
    max_idx = df['Absolute Magnitude'].idxmax()
    return (df.loc[max_idx, 'Name'], df.loc[max_idx, 'Absolute Magnitude'])


def closest_to_earth(df):
    """
    Returns the name of the asteroid closest to Earth based on Miss Distance.
    """
    closest_idx = df['Miss Dist.(kilometers)'].idxmin()
    return df.loc[closest_idx, 'Name']


def common_orbit(df):
    """
    Returns a dictionary of Orbit ID counts.
    """
    return df['Orbit ID'].value_counts().to_dict()


def min_max_diameter(df):
    """
    Counts asteroids with max diameter above the global average.
    """
    avg_max_dia = df['Est Dia in KM(max)'].mean()
    count = len(df[df['Est Dia in KM(max)'] > avg_max_dia])
    return count


# --- Visualization Section ---

def plt_hist_diameter(df):
    """
    Plots a histogram of the average asteroid diameters.
    """
    avg_diameter = (df['Est Dia in KM(min)'] + df['Est Dia in KM(max)']) / 2
    plt.figure(figsize=(10, 6))
    plt.hist(avg_diameter, bins=100, color='skyblue', edgecolor='black', label='Asteroids')
    plt.title('Distribution of Average diameter size')
    plt.xlabel('Average Value')
    plt.ylabel('Count')
    plt.legend()
    plt.grid(axis='y', linestyle='--', alpha=0.7)
    plt.show()


def plt_hist_common_orbit(df):
    """
    Plots a histogram of Minimum Orbit Intersection.
    """
    plt.figure(figsize=(10, 6))
    plt.hist(df['Minimum Orbit Intersection'], bins=10, color='steelblue', edgecolor='black')
    plt.title('Distribution of Asteroids by Minimum Orbit Intersecion')
    plt.xlabel('Min Orbit Intersection')
    plt.ylabel('Number of Asteroids')
    plt.grid(axis='y', linestyle='--', alpha=0.7)
    plt.show()


def plt_pie_hazard(df):
    """
    Displays a pie chart of hazardous vs non-hazardous asteroids.
    """
    counts = df['Hazardous'].value_counts()
    plt.figure(figsize=(7, 7))
    plt.pie(counts, labels=counts.index, autopct='%1.1f%%',
            colors=['lightcoral', 'lightblue'], startangle=90, explode=(0, 0.1))
    plt.title('Percentage of Hazardous and Non-Hazardous Asteroids')
    plt.show()


def plt_linear_motion_magnitude(df):
    """
    Plots a linear regression of Miss Distance vs Speed.
    """
    x = df['Miss Dist.(kilometers)']
    y = df['Miles per hour']

    plt.figure(figsize=(10, 6))
    plt.scatter(x, y, alpha=0.5, s=20, label='Data points', color='steelblue')

    # Regression line calculation
    m, b = np.polyfit(x, y, 1)
    plt.plot(x, m * x + b, color='firebrick', linewidth=2, label='Regression line')

    plt.title('Linear Regression: Miss Dist. (kilometers) vs Miles per hour')
    plt.xlabel('Miss Dist. (kilometers)')
    plt.ylabel('Miles per hour')
    plt.legend()
    plt.grid(True, linestyle=':', alpha=0.6)
    plt.show()


# --- Main Block for Testing and Review ---
if __name__ == "__main__":
    # Step 1: Load
    raw_df = load_data(FILE_PATH)

    if raw_df is not None:
        # Step 2: Clean and Prepare
        df = mask_data(raw_df)
        rows, cols, headers = data_details(df)

        print(f"--- Data Summary ---")
        print(f"Rows: {rows}, Columns: {cols}")
        print(f"Headers: {headers}\n")

        # Step 3: Analysis Results
        print(f"--- Analysis Results ---")
        print(f"Max Absolute Magnitude: {max_absolute_magnitude(df)}")
        print(f"Closest Asteroid: {closest_to_earth(df)}")
        orbit_counts = common_orbit(df)
        print(f"Orbit ID counts: {orbit_counts}")
        print(f"Asteroids above average diameter: {min_max_diameter(df)}\n")

        # Step 4: Display Charts
        # Closing one chart window will automatically open the next one.
        print("Displaying charts...")
        plt_hist_diameter(df)
        plt_hist_common_orbit(df)
        plt_pie_hazard(df)
        plt_linear_motion_magnitude(df)


