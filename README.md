# Laptop Price Predictor

A machine learning-based web application that predicts laptop prices in Indian Rupees (INR) using linear regression. Built with Django framework and modern web technologies.

## 🚀 Features

- **Comprehensive Configuration**: Input all major laptop specifications including brand, processor, graphics, storage, and display features
- **Real-time Prediction**: Get instant price predictions based on your selected configuration
- **Price Range Estimation**: View predicted price ranges to understand market variations
- **User-friendly Interface**: Easy-to-use web interface with dropdown selections for all specifications
- **Responsive Design**: Works seamlessly on desktop, tablet, and mobile devices
- **Modern UI/UX**: Beautiful gradient design with smooth animations and transitions

## 🛠️ Technology Stack

### Backend
- **Python 3.11+**
- **Django 4.2.7** - Web framework
- **Scikit-learn 1.3.2** - Machine learning library
- **Pandas 2.1.3** - Data manipulation
- **NumPy 1.24.3** - Numerical computing
- **Linear Regression** - Machine learning algorithm

### Frontend
- **HTML5** - Markup
- **CSS3** - Styling with custom gradients and animations
- **JavaScript** - Interactive functionality
- **Bootstrap 5** - Responsive UI framework
- **Font Awesome** - Icons
- **jQuery** - DOM manipulation

## 📊 Machine Learning Model

The application uses a **Linear Regression** model trained on a comprehensive dataset of laptop specifications and prices. The model considers:

### Categorical Features:
- Brand/Company (Apple, Dell, HP, Lenovo, etc.)
- Laptop Type (Ultrabook, Notebook, Gaming, etc.)
- Screen Resolution (1920x1080, 2560x1440, etc.)
- CPU Brand (Intel Core i5, AMD Processor, etc.)
- GPU Brand (Intel, AMD, Nvidia)
- Operating System (Windows, Mac, Linux)

### Numerical Features:
- RAM (GB)
- Weight (kg)
- HDD Storage (GB)
- SSD Storage (GB)
- Pixels Per Inch (PPI)
- Touchscreen (Yes/No)
- IPS Display (Yes/No)

## 🚀 Installation & Setup

### Prerequisites
- Python 3.11 or higher
- pip (Python package installer)

### Installation Steps

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd laptop-price-predictor
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run database migrations**
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

4. **Start the development server**
   ```bash
   python manage.py runserver
   ```

5. **Open your browser**
   Navigate to `http://127.0.0.1:8000/`

## 📁 Project Structure

```
laptop_price_prediction/
├── laptop_price_prediction/     # Django project settings
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── predictor/                   # Main application
│   ├── ml_model.py             # Machine learning model
│   ├── views.py                # Django views
│   ├── urls.py                 # URL routing
│   └── admin.py
├── templates/                   # HTML templates
│   ├── base.html               # Base template
│   └── predictor/
│       ├── index.html          # Main prediction page
│       └── about.html          # About page
├── static/                      # Static files
│   ├── css/
│   │   └── style.css           # Custom styles
│   └── js/
│       └── main.js             # JavaScript functionality
├── laptop.csv                   # Training dataset
├── requirements.txt             # Python dependencies
├── manage.py                    # Django management script
└── README.md                   # Project documentation
```

## 🎯 How to Use

1. **Access the Application**
   - Open your web browser
   - Navigate to `http://127.0.0.1:8000/`

2. **Configure Laptop Specifications**
   - Select laptop brand from the dropdown
   - Choose laptop type (Ultrabook, Notebook, Gaming, etc.)
   - Pick screen resolution
   - Select CPU and GPU brands
   - Choose operating system
   - Configure RAM, storage, and other specifications

3. **Get Price Prediction**
   - Click "Predict Price" button
   - View the predicted price in INR
   - See the estimated price range

4. **Try Different Configurations**
   - Use "Try Another Configuration" button to reset the form
   - Experiment with different specifications

## 🔧 API Endpoints

### POST `/predict/`
Predicts laptop price based on provided specifications.

**Request Body:**
```json
{
    "company": "Apple",
    "type_name": "Ultrabook",
    "screen_resolution": "1920x1080",
    "cpu_brand": "Intel Core i5",
    "gpu_brand": "Intel",
    "os": "Mac",
    "ram": 8,
    "weight": 2.0,
    "hdd": 0,
    "ssd": 256,
    "ppi": 141.0,
    "touchscreen": 0,
    "ips": 1
}
```

**Response:**
```json
{
    "success": true,
    "predicted_price": 75000.0,
    "price_formatted": "₹75,000.00"
}
```

## 📈 Model Performance

The linear regression model provides:
- **High Accuracy**: Based on comprehensive training data
- **Fast Predictions**: Real-time price estimation
- **Price Ranges**: ±10% accuracy range for market variations

## 🎨 Features

### User Interface
- **Responsive Design**: Works on all device sizes
- **Modern UI**: Gradient backgrounds and smooth animations
- **Interactive Forms**: Real-time validation and feedback
- **Loading Animations**: Visual feedback during predictions

### Functionality
- **Form Validation**: Ensures all required fields are filled
- **Error Handling**: Graceful error messages and recovery
- **Keyboard Shortcuts**: Ctrl+Enter to submit, Escape to reset
- **Auto-save**: Form data persistence during session

## 🔍 Data Source

The model is trained on a comprehensive dataset containing:
- **1000+ laptop samples** from various brands
- **Multiple price ranges** from budget to premium
- **Diverse specifications** covering all major laptop types
- **Indian market prices** in INR currency

## 🛡️ Security Features

- **CSRF Protection**: Built-in Django security
- **Input Validation**: Server-side and client-side validation
- **Error Handling**: Secure error messages without exposing system details

## 🚀 Deployment

### Production Deployment
1. Set `DEBUG = False` in settings.py
2. Configure `ALLOWED_HOSTS`
3. Set up a production database
4. Use a production web server (Gunicorn, uWSGI)
5. Configure static file serving

### Environment Variables
```bash
SECRET_KEY=your-secret-key
DEBUG=False
ALLOWED_HOSTS=your-domain.com
```

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## 📝 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🙏 Acknowledgments

- Django framework for the web framework
- Scikit-learn for machine learning capabilities
- Bootstrap for responsive UI components
- Font Awesome for icons

## 📞 Support

For support and questions:
- Create an issue in the repository
- Contact the development team
- Check the documentation

---

**Built with ❤️ using Django and Machine Learning** 