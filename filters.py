import pandas as pd
import numpy as np

DATA_PATH = "data/Crimes_-_2001_to_Present.csv"


def load_data():
    """Load and preprocess the crimes dataset."""
    df = pd.read_csv(DATA_PATH, low_memory=False)

    # Parse date column
    df['Date'] = pd.to_datetime(df['Date'], format='%m/%d/%Y %I:%M:%S %p', errors='coerce')
    df['Year'] = pd.to_numeric(df['Year'], errors='coerce').fillna(df['Date'].dt.year)
    df['Month'] = df['Date'].dt.month
    df['Month_Name'] = df['Date'].dt.strftime('%b')
    df['Hour'] = df['Date'].dt.hour
    df['DayOfWeek'] = df['Date'].dt.day_name()

    # Clean boolean columns
    df['Arrest'] = df['Arrest'].astype(str).str.lower().map({'true': True, 'false': False, '1': True, '0': False})
    df['Domestic'] = df['Domestic'].astype(str).str.lower().map({'true': True, 'false': False, '1': True, '0': False})

    # Drop rows with missing primary type
    df = df.dropna(subset=['Primary Type'])

    # Sample for performance if dataset is too large
    if len(df) > 300000:
        df = df.sample(n=300000, random_state=42)

    return df


def apply_filters(df, year_range, primary_types, location_types, arrest_filter,
                  domestic_filter, search_text, district_range):
    """Apply all sidebar filters to the dataframe."""
    filtered = df.copy()

    # Year range filter
    filtered = filtered[
        (filtered['Year'] >= year_range[0]) & (filtered['Year'] <= year_range[1])
    ]

    # Primary type filter
    if primary_types:
        filtered = filtered[filtered['Primary Type'].isin(primary_types)]

    # Location description filter
    if location_types:
        filtered = filtered[filtered['Location Description'].isin(location_types)]

    # Arrest filter
    if arrest_filter != 'All':
        val = True if arrest_filter == 'Yes' else False
        filtered = filtered[filtered['Arrest'] == val]

    # Domestic filter
    if domestic_filter != 'All':
        val = True if domestic_filter == 'Yes' else False
        filtered = filtered[filtered['Domestic'] == val]

    # Text search on Block / Description columns
    if search_text:
        filtered = filtered[
            filtered['Block'].str.contains(search_text, case=False, na=False) |
            filtered['Description'].str.contains(search_text, case=False, na=False)
        ]

    # District range filter
    filtered = filtered.copy()
    filtered['District_num'] = pd.to_numeric(filtered['District'], errors='coerce')
    filtered = filtered[
        (filtered['District_num'] >= district_range[0]) &
        (filtered['District_num'] <= district_range[1])
    ]

    return filtered
