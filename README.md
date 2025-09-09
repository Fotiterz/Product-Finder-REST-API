# Product Finder Web App

A simple web application built with Flask and MongoDB, offering product search with filters, management functions, and content-based recommendations.

---

##  Features

- **Search & Filter Products**  
  - Text-based product search by name  
  - Apply filters (e.g., categories, price ranges—extendable as needed)

- **Manage Products**  
  - Add new products  
  - Update existing product entries

- **Recommendation Engine**  
  - Basic content-based recommendations using cosine similarity (via NumPy)

- **Frontend Interface**  
  - HTML/CSS/JavaScript templates for product listing and interaction  
  - Clean UI with `/products.html`, `/homepage.html`, and custom CSS/JS styles

- **RESTful API Endpoints**  
  - Flask-based backend allows easy integration with frontend or external services

---

##  Technologies Used

- **Backend**: Python, Flask  
- **Database**: MongoDB (NoSQL document storage)  
- **Frontend**: HTML, CSS, JavaScript  
- **Statistics & ML**: NumPy (for similarity calculations)


##  Getting Started

### Prerequisites

Make sure your environment includes:

- Python 3.x  
- MongoDB (running locally or remotely)  
- Package manager (`pip` recommended)

### Installation
**Clone the repository**  

   git clone https://github.com/panamyrt/Product-Finder-REST-API.git 
   
   cd Product-Finder-Web-REST-API
   
   Install dependencies: pip install flask flask-pymongo flask-cors numpy
   
   Start MongoDB locally at mongodb://127.0.0.1:27017/pspi
   
   Run: sudo systemctl start mongod
   
   Run the application: python app.py
   
   Open in browser: http://127.0.0.1:5000
