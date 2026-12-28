
from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <!DOCTYPE html>
    <html>
    <head>
        <title>My Shopping Website</title>

        <style>
            body {
                margin: 0;
                font-family: Arial;
                background: #f1f3f6;
                text-align: center;
            }

            header {
                background: #2874f0;
                color: white;
                padding: 20px;
            }

            .welcome {
                background: white;
                margin: 25px;
                padding: 25px;
                border-radius: 10px;
            }

            .products {
                display: flex;
                justify-content: center;
                flex-wrap: wrap;
                gap: 20px;
                padding: 20px;
            }

            .card {
                background: white;
                width: 220px;
                padding: 15px;
                border-radius: 10px;
                box-shadow: 0 2px 8px #ccc;
            }

            .card img {
                width: 200px;
                height: 160px;
                object-fit: cover;
                border-radius: 8px;
            }

            button {
                background: #2874f0;
                color: white;
                border: none;
                padding: 10px 20px;
                border-radius: 5px;
                cursor: pointer;
            }

            footer {
                background: #222;
                color: white;
                padding: 15px;
            }
        </style>
    </head>

    <body>

        <header>
            <h1>MY ONLINE SHOPPING STORE</h1>
            <p>Your One-Stop Shopping Destination</p>
        </header>

        <div class="welcome">
            <h2>Welcome to Online Shopping!</h2>
            <p>Discover amazing products at affordable prices.</p>
            <p>Shop your favourite products from home!</p>
        </div>

        <h2>Our Products</h2>

        <div class="products">

            <div class="card">
                <img src="https://images.unsplash.com/photo-1505740420928-5e560c06d30e?w=400">
                <h3>Headphones</h3>
                <p>Price: Rs.999</p>
                <button onclick="alert('Headphones selected!')">
                    Shop Now
                </button>
            </div>

            <div class="card">
                <img src="https://images.unsplash.com/photo-1523275335684-37898b6baf30?w=400">
                <h3>Smart Watch</h3>
                <p>Price: Rs.1499</p>
                <button onclick="alert('Smart Watch selected!')">
                    Shop Now
                </button>
            </div>

            <div class="card">
                <img src="https://images.unsplash.com/photo-1542291026-7eec264c27ff?w=400">
                <h3>Shoes</h3>
                <p>Price: Rs.1999</p>
                <button onclick="alert('Shoes selected!')">
                    Shop Now
                </button>
            </div>

            <div class="card">
                <img src="https://images.unsplash.com/photo-1526170375885-4d8ecf77b99f?w=400">
                <h3>Camera</h3>
                <p>Price: Rs.4999</p>
                <button onclick="alert('Camera selected!')">
                    Shop Now
                </button>
            </div>

        </div>

        <footer>
            <p>Thank You for Visiting Our Website!</p>
            <p>Copyright 2026 My Online Shopping Store</p>
        </footer>

    </body>
    </html>
    """

if __name__ == "__main__":
    app.run(debug=True)
