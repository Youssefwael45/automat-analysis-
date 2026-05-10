import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
import sys
import os

def load_data():
    # Search for CSV files in directory and let user choose one
    folder_path = r"D:\Study\UNI\semester 8\advanced programing\project\csv files"
    
    # List all files in folder
    all_files = os.listdir(folder_path)
    
    # Find only CSV files
    csv_files = []
    for file in all_files:
        if file.endswith(".csv"):
            csv_files.append(file)
    
    # Check if CSV files found
    if len(csv_files) == 0:
        print("❌ Error: No CSV files found in folder.")
        sys.exit()
    
    # Show CSV files with numbers
    print("\n📋 CSV Files Found:")
    print("=" * 50)
    for i in range(len(csv_files)):
        print(f"[{i}] {csv_files[i]}")
    print("=" * 50)
    
    # User chooses file
    try:
        choice = int(input("\n🔢 Select file number: "))
        
        # Check if choice is valid
        if choice < 0 or choice >= len(csv_files):
            print(f"❌ Error: Choose number between 0 and {len(csv_files) - 1}")
            sys.exit()
        
        # Get full file path
        file_path = os.path.join(folder_path, csv_files[choice])
        
    except ValueError:
        print("❌ Error: Please enter a valid number.")
        sys.exit()
    
    # Load CSV file
    try:
        df = pd.read_csv(file_path)
        
        # Check if empty
        if len(df) == 0:
            print("❌ Error: CSV file is empty.")
            sys.exit()
        
        # Check if only 1 row
        if len(df) == 1:
            print("⚠️  Warning: File has only 1 row.")
        
        print(f"✅ Loaded: {csv_files[choice]}")
        print(f"   Rows: {len(df)}, Columns: {len(df.columns)}")
        return df
        
    except Exception as e:
        print(f"❌ Error: {e}")
        sys.exit()

def clean_data(df):
    print("\n🧹 Starting Data Cleaning Process...")
    # ==============================
    # STEP 0: Detect ID / useless columns
    # ==============================
    columns_to_drop = []

    for col in df.columns:
        col_name = str(col).lower()

        if (
            col_name.endswith('_id') or col_name == 'id'
            or 'unnamed' in col_name
            or 'index' in col_name
        ):
            columns_to_drop.append(col)

    if columns_to_drop:
        print("\n🔍 Found potential ID / Index columns:")
        for col in columns_to_drop:
            choice = input(f"Do you want to remove '{col}'? (y/n): ").strip().lower()
            if choice == 'y':
                df = df.drop(columns=[col])
                print(f"   ✔ Removed: {col}")

    # ==============================
    # STEP 1: Data Profiling BEFORE
    # ==============================
    print("\n📊 DATA PROFILE BEFORE CLEANING:")
    print(f"   - Total Rows: {len(df)}")
    print(f"   - Total Columns: {df.shape[1]}")
    print(f"   - Duplicates: {df.duplicated().sum()}")
    print(f"   - Missing Values: {df.isnull().sum().sum()}")

    original_rows = len(df)

    # ==============================
    # STEP 2: Remove duplicates
    # ==============================
    df = df.drop_duplicates()
    duplicates_removed = original_rows - len(df)

    # ==============================
    # STEP 3: Smart column handling
    # ==============================
    print("\n🔄 Processing columns:")

    for col in df.columns:
        if df[col].dtype == 'object':

            # Try datetime conversion
            try:
                temp = pd.to_datetime(df[col], errors='coerce')
                success_rate = (temp.notna().sum() / len(df)) * 100

                if success_rate > 80:
                    df[col] = temp
                    print(f"   ✔ {col}: Converted to datetime ({success_rate:.1f}%)")
                    continue
            except:
                pass

            # Try numeric conversion
            try:
                temp = pd.to_numeric(df[col], errors='coerce')
                success_rate = (temp.notna().sum() / len(df)) * 100

                if success_rate > 80:
                    df[col] = temp
                    print(f"   ✔ {col}: Converted to numeric ({success_rate:.1f}%)")
                else:
                    print(f"   ✔ {col}: Kept as text ({success_rate:.1f}% numeric)")
            except:
                print(f"   ✔ {col}: Kept as text")

    # ==============================
    # STEP 4: Remove fully empty rows
    # ==============================
    df = df.dropna(how='all')

    # ==============================
    # STEP 5: Handle missing values
    # ==============================
    for col in df.columns:
        if pd.api.types.is_numeric_dtype(df[col]):
            df[col] = df[col].fillna(df[col].median())  # better than 0
        else:
            df[col] = df[col].fillna('Unknown')

    new_rows = len(df)

    # ==============================
    # STEP 6: Data Profiling AFTER
    # ==============================
    print("\n📊 DATA PROFILE AFTER CLEANING:")
    print(f"   - Total Rows: {len(df)}")
    print(f"   - Total Columns: {df.shape[1]}")

    numeric_count = df.select_dtypes(include=[np.number]).shape[1]
    text_count = df.select_dtypes(include=['object']).shape[1]

    print(f"   - Numeric Columns: {numeric_count}")
    print(f"   - Text Columns: {text_count}")

    print("\n✅ Cleaning Complete!")
    print(f"   - Duplicates Removed: {duplicates_removed}")
    print(f"   - Rows Removed (All NULL): {original_rows - new_rows}")
    print(f"   - Final Size: {new_rows} rows, {df.shape[1]} columns")

    return df

def select_columns(df, prompt_x="Select column for X-axis: ", prompt_y="Select column for Y-axis: "):
    # Helper function to let the user pick columns by number
    print("\n--- Available Columns ---")
    for i, col in enumerate(df.columns):
        print(f"[{i}] {col} ({df[col].dtype})")
    
    try:
        x_idx = int(input(f"\n{prompt_x}"))
        y_idx = int(input(f"{prompt_y}"))
        
        col_x = df.columns[x_idx]
        col_y = df.columns[y_idx]
        return col_x, col_y
    except (ValueError, IndexError):
        print("❌ Invalid selection. Please enter the number corresponding to the column.")
        return None, None
def show_statistics(df):
    # Display basic statistics, correlation matrix, and data profiling
    numeric_df = df.select_dtypes(include=[np.number])
    
    if numeric_df.empty:
        print("❌ No numeric columns found in the dataset.")
        return
    
    print("\n📈 --- STATISTICAL SUMMARY ---")
    print("=" * 70)
    
    # DataFrame for the stats
    stats_df = pd.DataFrame()
    stats_df['Mean'] = numeric_df.mean()
    stats_df['Median'] = numeric_df.median()
    stats_df['Std_Dev'] = numeric_df.std()
    stats_df['Min'] = numeric_df.min()
    stats_df['Max'] = numeric_df.max()
    
    # Print the table and round the numbers so they look clean
    print(stats_df.round(4))
    
    # Display correlation matrix
    if len(numeric_df.columns) > 1:
        print("\n\n📊 --- CORRELATION MATRIX ---")
        correlation = numeric_df.corr()
        print(correlation.round(4).to_string())
        
        # Visualize correlation matrix as heatmap
        plt.figure(figsize=(10, 8))
        sns.heatmap(correlation, annot=True, cmap='coolwarm', center=0, fmt='.2f')
        plt.title("Correlation Heatmap")
        plt.tight_layout()
        plt.show()
    else:
        print("\n⚠️  Need at least 2 numeric columns to show correlation matrix.")
        
def visualize_data(df):
    """
    Renders interactive visualization supporting 5 common chart types.
    Easy to understand and widely used visualization options.
    """
    print("\n📊 --- Interactive Visualization ---")
    
    # Validate minimum dataset size requirement for visualization
    if len(df) < 2:
        print("❌ Dataset too small. Need at least 2 rows for visualization.")
        return
    
    col_x, col_y = select_columns(df)
    
    if not col_x or not col_y:
        return

    print("\nChoose Visualization Type:")
    print("1. Scatter Plot (Best for seeing patterns between numbers)")
    print("2. Line Chart (Best for trends and time series)")
    print("3. Bar Chart (Best for comparing categories)")
    print("4. Histogram (Best for seeing distribution of values)")
    print("5. Pie Chart (Best for showing proportions)")
    
    choice = input("Enter choice (1-5): ")

    # Initialize matplotlib figure with standard dimensions
    plt.figure(figsize=(12, 6))
    
    try:
        if choice == '1':
            # Scatter plot - patterns between two numeric variables
            if pd.api.types.is_numeric_dtype(df[col_x]) and pd.api.types.is_numeric_dtype(df[col_y]):
                plt.scatter(df[col_x], df[col_y], color='blue', alpha=0.6, s=50)
                plt.title(f"{col_y} vs {col_x}")
                plt.xlabel(col_x)
                plt.ylabel(col_y)
            else:
                print("⚠️  Scatter plot requires numeric variables for both X and Y axes.")
                return
                
        elif choice == '2':
            # Line chart - trends over time or sequences
            try:
                df_sorted = df.sort_values(by=col_x)
                plt.plot(df_sorted[col_x].astype(str), df_sorted[col_y], color='green', marker='o', linewidth=2)
                plt.title(f"{col_y} vs {col_x}")
                plt.xlabel(col_x)
                plt.ylabel(col_y)
                plt.xticks(rotation=90, fontsize=8)
            except Exception as e:
                print(f"⚠️  Could not create line chart: {e}")
                return
                
        elif choice == '3':
            # Bar chart - comparing categories
            if pd.api.types.is_numeric_dtype(df[col_y]):
                grouped_df = df.groupby(col_x)[col_y].mean().sort_values(ascending=False).head(15)
                plt.bar(grouped_df.index.astype(str), grouped_df.values, color='orange', alpha=0.7)
                plt.title(f"Average {col_y} by {col_x}")
                plt.xlabel(col_x)
                plt.ylabel(f"Average {col_y}")
                plt.xticks(rotation=45)
            else:
                print(f"⚠️  Y-axis must be numeric for bar chart.")
                return
            
        elif choice == '4':
            # Histogram - distribution of single numeric variable
            if pd.api.types.is_numeric_dtype(df[col_x]):
                plt.hist(df[col_x].dropna(), bins=30, color='purple', alpha=0.7, edgecolor='black')
                plt.title(f"Distribution of {col_x}")
                plt.xlabel(col_x)
                plt.ylabel("Frequency")
            else:
                print("⚠️  Histogram requires a numeric variable.")
                return
                
        elif choice == '5':
            # Pie chart - proportions and percentages
            if pd.api.types.is_numeric_dtype(df[col_y]):
                grouped_df = df.groupby(col_x)[col_y].sum().sort_values(ascending=False).head(10)
                plt.pie(grouped_df.values, labels=grouped_df.index.astype(str), autopct='%1.1f%%', startangle=140)
                plt.title(f"Top 10: Total {col_y} by {col_x}")
                plt.axis('equal')
            else:
                print(f"⚠️  Y-axis must be numeric for pie chart.")
                return

        else:
            print("❌ Invalid choice. Please enter a number between 1 and 5.")
            return
            
        # Optimize subplot parameters for specified figure area
        plt.tight_layout() 
        plt.show()
        
    except ValueError as e:
        print(f"❌ Type Conversion Error: ({e})")
    except Exception as e:
        print(f"❌ Visualization Error: {e}")
