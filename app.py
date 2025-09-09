# BEGIN CODE HERE
from flask import Flask, jsonify, request, make_response,send_file, redirect, url_for
from flask_pymongo import PyMongo
from flask_cors import CORS
from pymongo import TEXT
import json
import numpy as np
import uuid
# END CODE HERE

app = Flask(__name__)
app.config["MONGO_URI"] = "mongodb://127.0.0.1:27017/pspi"
CORS(app)
mongo = PyMongo(app)
mongo.db.products.create_index([("name", TEXT)])


@app.route('/')
def home():
   return send_file('homepage.html')

@app.route('/products')
def products():
    return send_file('products.html')
    
    
@app.route('/homepage.html')
def redirect_to_homepage():
    return send_file('homepage.html')

@app.route('/products.html')
def redirect_to_products_page():
    return redirect(url_for('products'))
    
        
@app.route('/logo.png')
def logo():
    return send_file('logo.png')
    
@app.route('/image-1.jpg')
def image1():
    return send_file("image-1.jpg")
    
@app.route('/image-2.jpg')
def image2():
    return send_file('image-2.jpg')
 
@app.route('/image-3.jpg')
def image3():
    return send_file('image-3.jpg')
    
@app.route('/products.css')
def products_css():
    return send_file('products.css')
 
@app.route('/products.js')
def products_js():
    return send_file('products.js')
     
@app.route('/homepage.css')
def homepage_css():
    return send_file('homepage.css')




@app.route("/search", methods=["GET"])
def search():
    # BEGIN CODE HERE
    name = request.args.get('name')
    if not name:
        return jsonify({"error": "Name parameter is required"}), 400

    try:
        # Χρήση regex για μερική αναζήτηση και ταξινόμηση κατά φθίνουσα σειρά της τιμής
        results = mongo.db.products.find({"name": {"$regex": name, "$options": "i"}}).sort("price", -1)
        products = []
        for result in results:
            product = {
                "id": result.get("id"),
                "name": result.get("name"),
                "production_year": result.get("production_year"),
                "price": result.get("price"),
                "color": result.get("color"),
                "size": result.get("size")
            }
            products.append(product)
        
        response = make_response(json.dumps(products, ensure_ascii=False))
        response.mimetype = 'application/json'
        return response
    except Exception as e:
        return jsonify({"error": str(e)}), 500
    # END CODE HERE


@app.route("/add-product", methods=["POST"])
def add_product():
    # BEGIN CODE HERE
    new_product = request.json
    
    if not new_product:
        return jsonify({"error": "Invalid input"}), 400
    
    try:
        # Έλεγχος αν το πεδίο "Name" υπάρχει στο JSON
        if "name" not in new_product:
            return jsonify({"error": "Missing field: name"}), 400
        
        # Έλεγχος αν το πεδίο "color" περιέχει έναν έγκυρο κωδικό
        valid_colors = [1, 2, 3]
        if "color" in new_product and new_product["color"] not in valid_colors:
            return jsonify({"error": "Invalid color code"}), 400
        
        # Έλεγχος αν το πεδίο "size" περιέχει έναν έγκυρο κωδικό
        valid_sizes = [1, 2, 3, 4]
        if "size" in new_product and new_product["size"] not in valid_sizes:
            return jsonify({"error": "Invalid size code"}), 400

        exists = mongo.db.products.find_one({"name": new_product["name"]})
        if exists:
            # Διαγραφή υπάρχοντος εγγράφου
            mongo.db.products.delete_one({"name": new_product["name"]})

        # Προσθήκη νέου εγγράφου
        new_product["id"] = str(uuid.uuid4())

        mongo.db.products.insert_one(new_product)
        return jsonify({"message": "Document added!"})
    except Exception as e:
        return jsonify({"error": str(e)}), 500
        
    # END CODE HERE


@app.route("/content-based-filtering", methods=["POST"])
def content_based_filtering():
    # BEGIN CODE HERE
    return ""
    # END CODE HERE


@app.route("/crawler", methods=["GET"])
def crawler():
    # BEGIN CODE HERE
    return ""
    # END CODE HERE
    

if __name__ == '__main__':
    app.run(debug=True)
