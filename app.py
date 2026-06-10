from flask import Flask, request, render_template

app = Flask(__name__)

# Base de datos local de productos
PRODUCTOS_CAFETERIA = [
    {
        "nombre": "Espresso Intenso",
        "categoria": "Café Caliente",
        "descripcion": "Extracción pura de granos seleccionados con un toque sutil de avellana.",
        "precio": 2.50,
        "disponible": True,
        "imagen": "https://images.unsplash.com/photo-1514432324607-a09d9b4aefdd?q=80&w=400"
    },
    {
        "nombre": "Iced Caramel Macchiato",
        "categoria": "Café Frío",
        "descripcion": "Espresso con leche fría, hielo y un delicioso espiral de jarabe de caramelo.",
        "precio": 4.20,
        "disponible": True,
        "imagen": "https://images.unsplash.com/photo-1461023058943-07fcbe16d735?q=80&w=400"
    },
    {
        "nombre": "Cappuccino Vainilla",
        "categoria": "Café Caliente",
        "descripcion": "Cremosa espuma de leche con nuestro espresso de la casa y esencia de vainilla.",
        "precio": 3.80,
        "disponible": True,
        "imagen": "https://images.unsplash.com/photo-1534778101976-62847782c213?q=80&w=400"
    },
    {
        "nombre": "Iced Matcha Latte",
        "categoria": "Café Frío",
        "descripcion": "Té matcha japonés premium batido con leche fría de tu elección y un toque de miel.",
        "precio": 4.50,
        "disponible": True,
        "imagen": "https://images.unsplash.com/photo-1536256263959-770b48d82b0a?q=80&w=400"
    },
    {
        "nombre": "Cold Brew Tonic",
        "categoria": "Café Frío",
        "descripcion": "Café extraído en frío por 18 horas, mezclado con agua tónica premium y una rodaja de limón.",
        "precio": 4.50,
        "disponible": True,
        "imagen": "https://images.unsplash.com/photo-1517701604599-bb29b565090c?q=80&w=400"
    },
    {
        "nombre": "Cheesecake de Frutos Rojos",
        "categoria": "Postres",
        "descripcion": "Base crujiente de galleta con crema de queso horneada, cubierta de coulis artesanal de fresas y moras.",
        "precio": 4.80,
        "disponible": True,
        "imagen": "https://images.unsplash.com/photo-1533134242443-d4fd215305ad?q=80&w=400"
    }
]

@app.route("/", methods=["GET", "POST"])
def inicio():
    mensaje = ""
    if request.method == "POST":
        codigo = request.form.get("codigo", "")
        nombres = request.form.get("nombres", "")
        apellidos = request.form.get("apellidos", "")
        
        if codigo and nombres:
            with open("personas.txt", "a", encoding="utf-8") as archivo:
                archivo.write(f"{codigo},{nombres},{apellidos}\n")
            mensaje = "Registro almacenado correctamente."
            
    # CORREGIDO AQUÍ: Se envía como productos
    return render_template("index.html", productos=PRODUCTOS_CAFETERIA, mensaje=mensaje)

if __name__ == "__main__":
    # Recuerda que configuraste el puerto 8080, así que entrarás a http://127.0.0.1:8080
    app.run(debug=True, port=8080)