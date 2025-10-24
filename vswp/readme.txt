📂 Project Structure
csharp
Copy
Edit
water-footprint-app/
│
├── templates/
│   ├── index.html
│   ├── crops.html
│   ├── dishes.html
│   └── virtual_water.html
│
├── static/                  # (Optional for CSS/JS/Images)
│
├── app.py                   # Main Flask application
├── requirements.txt         # Python dependencies
└── README.md                # Project overview
🚀 Features
🌾 Crops: Select a crop to view its water footprint data from the database.

🍛 Dishes: View water usage per dish based on its ingredients.

🌊 Virtual Water: Explore water embedded in crops exported from India.

🛠️ Tech Stack
Backend: Python, Flask

Database: MySQL

Frontend: HTML (Jinja2 templating), Bootstrap (optional)

Connector: mysql-connector-python

⚙️ Setup Instructions
Clone the repository

bash
Copy
Edit
git clone https://github.com/yourusername/water-footprint-app.git
cd water-footprint-app
Install dependencies

bash
Copy
Edit
pip install -r requirements.txt
Configure MySQL
Update your MySQL credentials in app.py:

python
Copy
Edit
db_config = {
    "host": "localhost",
    "user": "root",
    "password": "your_password",
    "database": "water_footprint"
}
Create Database & Import Tables

Use your MySQL client to create the water_footprint database.

Import the tables:

crop_water_footprint

dish_data

virtual_water_export

Run the Flask app

bash
Copy
Edit
python app.py
Visit http://127.0.0.1:5000 in your browser.

📊 Database Tables Overview
1. crop_water_footprint
Column	Description
Product	Crop name
Green_Water	Rainwater usage
Blue_Water	Irrigation water usage
Grey_Water	Pollution-related water usage

2. dish_data
Column	Description
dishes	Dish name
water_usage	Total water usage (L/kg)

3. virtual_water_export
Column	Description
Crop_Product	Exported crop name
Water_Export	Water used (in million m³/year)

