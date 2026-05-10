from auto_analysis_functions import load_data, clean_data, visualize_data, show_statistics

if __name__ == "__main__":
    print("=======================================")
    print(" Welcome to Smart Data Engine")
    print("=======================================")
    
    df = load_data()
    
    while True:
        print("\n--- Main Menu ---")
        print("1. Clean and Standardize Data")
        print("2. View Data Statistics & Correlation")
        print("3. Create Interactive Visualization")
        print("5. Exit")
        
        choice = input("Enter your choice (1-5): ")
        
        if choice == '1':
            df = clean_data(df)
        elif choice == '2':
            show_statistics(df)
        elif choice == '3':
            visualize_data(df)
        elif choice == '4':
            print("Exiting program. Goodbye!")
            break
        else:
            print("❌ Invalid choice. Try again.")
