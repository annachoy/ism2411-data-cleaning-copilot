#import the libraries needed- pandas as pd
import pandas as pd
#load sales_data_raw.csv from data/raw/
def load_data(file_path):
    data = pd.read_csv(file_path)
    return data
#clean the data by standardizing column names
def clean_data(data):
    data.columns = [col.strip().lower().replace(' ', '_') for col in data.columns]
    return data
#next strip leading/trailing whitespace from product names and categories
def strip_whitespace(data):
    data['product_name'] = data['product_name'].str.strip()
    data['category'] = data['category'].str.strip()
    return data
#handle missing prices and quantities
def handle_missing_values(data):
    data['price'].fillna(data['price'].mean(), inplace=True)
    data['quantity'].fillna(0, inplace=True)
    return data
#remove rows with clearly invalid values
def remove_invalid_values(data):
    data = data[data['price'] >= 0]
    data = data[data['quantity'] >= 0]
    return data
#write the cleaned data to data/processed/sales_data_clean.csv
def save_cleaned_data(data, output_path):
    data.to_csv(output_path, index=False)
#main function to execute the cleaning steps
def main():         
    input_path = 'data/raw/sales_data_raw.csv'
    output_path = 'data/processed/sales_data_clean.csv'
    
    data = load_data(input_path)
    data = clean_data(data)
    data = strip_whitespace(data)
    data = handle_missing_values(data)
    data = remove_invalid_values(data)
    save_cleaned_data(data, output_path)
if __name__ == "__main__":
    main()      
    