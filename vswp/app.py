from flask import Flask, render_template, request
import mysql.connector

app = Flask(__name__)

# Database configuration
db_config = {
    "host": "localhost",
    "user": "root",
    "password": "sivaraj12",
    "database": "water_footprint"
}

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/crops', methods=['GET', 'POST'])
def crops():
    conn = mysql.connector.connect(**db_config)
    cursor = conn.cursor(dictionary=True)
    
    cursor.execute("SELECT DISTINCT `Product` FROM crop_water_footprint")
    crops = [row['Product'] for row in cursor.fetchall()]
    
    results = []
    selected_crop = None
    
    if request.method == 'POST':
        selected_crop = request.form.get('crop')
        if selected_crop:
            cursor.execute("SELECT * FROM crop_water_footprint WHERE `Product` = %s", (selected_crop,))
            results = cursor.fetchall()
    
    cursor.close()
    conn.close()
    
    return render_template('crops.html', crops=crops, results=results, selected_crop=selected_crop)

@app.route('/dishes', methods=['GET', 'POST'])
def dishes():
    conn = mysql.connector.connect(**db_config)
    cursor = conn.cursor(dictionary=True)
    
    cursor.execute("SELECT DISTINCT `dishes` FROM dish_data")
    dishes = [row['dishes'] for row in cursor.fetchall()]
    
    results = []
    selected_dish = None
    
    if request.method == 'POST':
        selected_dish = request.form.get('dish')
        if selected_dish:
            cursor.execute("SELECT * FROM dish_data WHERE `dishes` = %s", (selected_dish,))
            results = cursor.fetchall()
    
    cursor.close()
    conn.close()
    
    return render_template('dishes.html', dishes=dishes, results=results, selected_dish=selected_dish)

@app.route('/virtual-water', methods=['GET', 'POST'])
def virtual_water():
    conn = mysql.connector.connect(**db_config)
    cursor = conn.cursor(dictionary=True)
    
    cursor.execute("SELECT DISTINCT `Crop_Product` FROM virtual_water_export")
    crops = [row['Crop_Product'] for row in cursor.fetchall()]
    
    results = []
    selected_crop = None
    
    if request.method == 'POST':
        selected_crop = request.form.get('crop')
        if selected_crop:
            cursor.execute("SELECT * FROM virtual_water_export WHERE `Crop_Product` = %s", (selected_crop,))
            results = cursor.fetchall()
    
    cursor.close()
    conn.close()
    
    return render_template('virtual_water.html', 
                         crops=crops, 
                         results=results, 
                         selected_crop=selected_crop)

if __name__ == '__main__':
    app.run(debug=True)