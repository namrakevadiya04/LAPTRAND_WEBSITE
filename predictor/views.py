from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import json
import os
from .ml_model import LaptopPricePredictor
import pandas as pd


predictor = LaptopPricePredictor()
model_file = 'predictor/laptop_model.pkl'
csv_file = 'laptop.csv'

def index(request):
    """Main page with the prediction form"""
    try:
       
        unique_values = predictor.get_unique_values(csv_file)
        
        
        unique_values['Cpu_brand'] = unique_values['Cpu brand']
        unique_values['Gpu_brand'] = unique_values['Gpu brand']
        
        
        allowed_ram = [4, 6, 8, 16, 32, 64]
        unique_values['Ram'] = [ram for ram in unique_values['Ram'] if ram in allowed_ram]
      
        unique_values['HDD'] = [hdd for hdd in unique_values['HDD'] if hdd != 0]
        
        
        excluded_ssd = [0, 180, 240, 768, 1000]
        unique_values['SSD'] = [ssd for ssd in unique_values['SSD'] if ssd not in excluded_ssd]
        
        
        if not os.path.exists(model_file):
            print("Training model...")
            predictor.train_model(csv_file)
            predictor.save_model(model_file)
        else:
            print("Loading existing model...")
            predictor.load_model(model_file)
            
            if predictor.original_data is None:
                print("Loading original data from CSV...")
                df = pd.read_csv(csv_file)
                predictor.original_data = df.copy()
        
        context = {
            'unique_values': unique_values
        }
        return render(request, 'predictor/index.html', context)
    
    except Exception as e:
        print(f"Error in index view: {e}")
        return render(request, 'predictor/index.html', {'error': str(e)})

@csrf_exempt
def predict_price(request):
    """API endpoint for price prediction"""
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            
         
            if predictor.model is None:
                if os.path.exists(model_file):
                    predictor.load_model(model_file)
                else:
                    predictor.train_model(csv_file)
                    predictor.save_model(model_file)
            
            
            if predictor.original_data is None:
                print("Loading original data for prediction...")
                df = pd.read_csv(csv_file)
                predictor.original_data = df.copy()
            
       
            features = {}
            
          
            features['Ram'] = int(data.get('ram', 8))
            features['Weight'] = float(data.get('weight', 2.0))
            features['Touchscreen'] = int(data.get('touchscreen', 0))
            features['Ips'] = int(data.get('ips', 0))
            features['ppi'] = float(data.get('ppi', 141.0))
            features['HDD'] = int(data.get('hdd', 0))
            features['SSD'] = int(data.get('ssd', 256))
            
         
            categorical_features = ['Company', 'TypeName', 'ScreenResolution', 'Cpu brand', 'Gpu brand', 'os']
            
            for feature in categorical_features:
                value = data.get(feature.lower().replace(' ', '_'), '')
                if feature in predictor.label_encoders:
                    try:
                        encoded_value = predictor.label_encoders[feature].transform([value])[0]
                        features[f'{feature}_encoded'] = encoded_value
                    except:

                        features[f'{feature}_encoded'] = 0
                else:
                    features[f'{feature}_encoded'] = 0
            
           
            screen_res = data.get('screen_resolution', '1920x1080')
            try:
                width = int(screen_res.split('x')[0])
                height = int(screen_res.split('x')[1])
            except:
                width, height = 1920, 1080
            
            features['resolution_width'] = width
            features['resolution_height'] = height
            features['screen_size'] = (width**2 + height**2)**0.5 / 96
            
            predicted_price = predictor.predict_price(features)
            
   
            price_inr = round(predicted_price, 2)
            
        
            similar_laptops = predictor.find_similar_laptops(predicted_price, price_range_percentage=20)
            
            print(f"Similar laptops found: {len(similar_laptops)}")
            if similar_laptops:
                print("Sample similar laptop:", similar_laptops[0])
            
            return JsonResponse({
                'success': True,
                'predicted_price': price_inr,
                'price_formatted': f"₹{price_inr:,.2f}",
                'similar_laptops': similar_laptops
            })
            
        except Exception as e:
            return JsonResponse({
                'success': False,
                'error': str(e)
            })
    
    return JsonResponse({'success': False, 'error': 'Invalid request method'})

def about(request):
    """About page"""
    try:

        if not os.path.exists(model_file):
            print("Training model for about page...")
            predictor.train_model(csv_file)
            predictor.save_model(model_file)
        else:
            print("Loading existing model for about page...")
            predictor.load_model(model_file)
        
     
        performance_metrics = predictor.get_performance_metrics()
        
    
        if not performance_metrics:
            print("No metrics found, retraining model...")
            predictor.train_model(csv_file)
            predictor.save_model(model_file)
            performance_metrics = predictor.get_performance_metrics()
        
        print(f"Performance metrics: {performance_metrics}")
        
        context = {
            'performance_metrics': performance_metrics
        }
        return render(request, 'predictor/about.html', context)
    except Exception as e:
        print(f"Error in about view: {e}")
        return render(request, 'predictor/about.html', {'performance_metrics': {}})
