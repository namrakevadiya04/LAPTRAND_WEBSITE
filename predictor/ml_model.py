import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import LabelEncoder, StandardScaler
from sklearn.metrics import mean_squared_error, r2_score
import pickle
import os

class LaptopPricePredictor:
    def __init__(self):
        self.model = None
        self.scaler = StandardScaler()
        self.label_encoders = {}
        self.feature_columns = []
        self.original_data = None  # Store original data for comparison
        self.performance_metrics = {}  # Store model performance metrics
        
    def load_and_preprocess_data(self, csv_file):
        """Load and preprocess the laptop data"""
        
        df = pd.read_csv(csv_file)
        
        
        self.original_data = df.copy()
        
       
        data = df.copy()
        
        
        data = data.dropna()
        
      
        categorical_columns = ['Company', 'TypeName', 'ScreenResolution', 'Cpu brand', 'Gpu brand', 'os']
        
        for col in categorical_columns:
            if col in data.columns:
                le = LabelEncoder()
                data[col + '_encoded'] = le.fit_transform(data[col].astype(str))
                self.label_encoders[col] = le
        
       
        data['resolution_width'] = data['ScreenResolution'].str.extract(r'(\d+)x').astype(float)
        data['resolution_height'] = data['ScreenResolution'].str.extract(r'x(\d+)').astype(float)
        data['resolution_width'] = data['resolution_width'].fillna(1920)
        data['resolution_height'] = data['resolution_height'].fillna(1080)
        
      
        data['screen_size'] = np.sqrt(data['resolution_width']**2 + data['resolution_height']**2) / 96
        
   
        self.feature_columns = [
            'Ram', 'Weight', 'Touchscreen', 'Ips', 'ppi', 'HDD', 'SSD',
            'resolution_width', 'resolution_height', 'screen_size'
        ]
        

        for col in categorical_columns:
            if col in data.columns:
                self.feature_columns.append(col + '_encoded')
        
        return data
    
    def train_model(self, csv_file):
        """Train the linear regression model"""
        
        data = self.load_and_preprocess_data(csv_file)
        
      
        X = data[self.feature_columns]
        y = data['Price']
        
    
        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
        
    
        X_train_scaled = self.scaler.fit_transform(X_train)
        X_test_scaled = self.scaler.transform(X_test)
        

        self.model = LinearRegression()
        self.model.fit(X_train_scaled, y_train)
        

        y_pred = self.model.predict(X_test_scaled)
        
        
        mse = mean_squared_error(y_test, y_pred)
        r2 = r2_score(y_test, y_pred)
        
  
        self.performance_metrics = {
            'mse': mse,
            'r2': r2,
            'feature_importance': dict(zip(self.feature_columns, self.model.coef_))
        }
        
        print(f"Model Performance:")
        print(f"Mean Squared Error: {mse:.2f}")
        print(f"R² Score: {r2:.4f}")
        
        return self.performance_metrics
    
    def predict_price(self, features):
        """Predict laptop price based on features"""
        if self.model is None:
            raise ValueError("Model not trained. Please train the model first.")
        
      
        feature_vector = []
        for col in self.feature_columns:
            if col in features:
                feature_vector.append(features[col])
            else:
                feature_vector.append(0)
        
     
        feature_vector_scaled = self.scaler.transform([feature_vector])
        
       
        prediction = self.model.predict(feature_vector_scaled)[0]
        
        return max(0, prediction)  
    
    def find_similar_laptops(self, predicted_price, price_range_percentage=20):
        """Find laptops with similar prices within a specified range"""
        if self.original_data is None:
            print("Warning: original_data is None, loading from CSV...")
            
            try:
                df = pd.read_csv('laptop.csv')
                self.original_data = df.copy()
            except Exception as e:
                print(f"Error loading CSV: {e}")
                return []
        
        print(f"Finding similar laptops for predicted price: ₹{predicted_price:,.2f}")
        print(f"Original data shape: {self.original_data.shape}")
        
        
        price_range = predicted_price * (price_range_percentage / 100)
        min_price = predicted_price - price_range
        max_price = predicted_price + price_range
        
        print(f"Price range: ₹{min_price:,.2f} - ₹{max_price:,.2f}")
        
        similar_laptops = self.original_data[
            (self.original_data['Price'] >= min_price) & 
            (self.original_data['Price'] <= max_price)
        ].copy()
        
        print(f"Found {len(similar_laptops)} laptops in price range")
        
        if len(similar_laptops) == 0:
          
            price_range_percentage = 50
            price_range = predicted_price * (price_range_percentage / 100)
            min_price = predicted_price - price_range
            max_price = predicted_price + price_range
            
            print(f"Expanding range to {price_range_percentage}%: ₹{min_price:,.2f} - ₹{max_price:,.2f}")
            
            similar_laptops = self.original_data[
                (self.original_data['Price'] >= min_price) & 
                (self.original_data['Price'] <= max_price)
            ].copy()
            
            print(f"Found {len(similar_laptops)} laptops in expanded range")
        
 
        similar_laptops['price_difference'] = abs(similar_laptops['Price'] - predicted_price)
        similar_laptops = similar_laptops.sort_values('price_difference')
        
       
        top_similar = similar_laptops.head(5)
        
        print(f"Selected {len(top_similar)} most similar laptops")
        
   
        similar_laptops_list = []
        for _, laptop in top_similar.iterrows():
            
            storage_parts = []
            if laptop['HDD'] > 0:
                storage_parts.append(f"{laptop['HDD']}GB HDD")
            if laptop['SSD'] > 0:
                storage_parts.append(f"{laptop['SSD']}GB SSD")
            
            storage = ", ".join(storage_parts) if storage_parts else "No storage specified"
            
            similar_laptops_list.append({
                'company': laptop['Company'],
                'type_name': laptop['TypeName'],
                'cpu_brand': laptop['Cpu brand'],
                'gpu_brand': laptop['Gpu brand'],
                'ram': laptop['Ram'],
                'storage': storage,
                'price': laptop['Price'],
                'price_difference': laptop['price_difference']
            })
        
        print(f"Returning {len(similar_laptops_list)} similar laptops")
        return similar_laptops_list
    
    def save_model(self, filepath):
        """Save the trained model and preprocessing objects"""
        model_data = {
            'model': self.model,
            'scaler': self.scaler,
            'label_encoders': self.label_encoders,
            'feature_columns': self.feature_columns,
            'original_data': self.original_data,
            'performance_metrics': self.performance_metrics
        }
        with open(filepath, 'wb') as f:
            pickle.dump(model_data, f)
    
    def load_model(self, filepath):
        """Load the trained model and preprocessing objects"""
        with open(filepath, 'rb') as f:
            model_data = pickle.load(f)
        
        self.model = model_data['model']
        self.scaler = model_data['scaler']
        self.label_encoders = model_data['label_encoders']
        self.feature_columns = model_data['feature_columns']
        self.original_data = model_data.get('original_data', None)
        self.performance_metrics = model_data.get('performance_metrics', {})
    
    def get_unique_values(self, csv_file):
        """Get unique values for dropdown options"""
        df = pd.read_csv(csv_file)
        unique_values = {}
        
        for column in df.columns:
            if column != 'Price':  # Exclude price column
                unique_values[column] = sorted(df[column].unique())
        
        return unique_values
    
    def get_performance_metrics(self):
        """Get model performance metrics"""
        return self.performance_metrics 