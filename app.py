from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <!DOCTYPE html>
    <html>
    <head>
        <title>Minha Página</title>
        <style>
            body {
                background: linear-gradient(135deg, #667eea, #764ba2);
                font-family: Arial;
                color: white;
                text-align: center;
                padding-top: 100px;
            }

            .card {
                background: rgba(255,255,255,0.1);
                padding: 40px;
                border-radius: 20px;
                width: 50%;
                margin: auto;
                box-shadow: 0 0 20px rgba(0,0,0,0.3);
            }

            h1 {
                font-size: 40px;
            }

            p {
                font-size: 18px;
            }

            button {
                padding: 10px 20px;
                border: none;
                border-radius: 10px;
                background: white;
                color: #764ba2;
                font-weight: bold;
                cursor: pointer;
                margin-top: 20px;
            }

            button:hover {
                background: #ddd;
            }
        </style>
    </head>
    <body>
        <div class="card">
            <h1>Oi, Me Chamo Lorraine!!</h1>
            <p>Estudando e tentando criar algo com Python! </p>
            <p>Área de interesse: Tecnologia </p>
            <button onclick="alert('Obrigada por visistar meu projeto de site 😄')">
                Clique aqui
            </button>
        </div>
    </body>
    </html>
    """

if __name__ == "__main__":
    app.run(debug=True)