from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_cors import CORS
from config import Config

db = SQLAlchemy()


def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    CORS(app)
    db.init_app(app)

    with app.app_context():
        from .routes import api_bp
        app.register_blueprint(api_bp, url_prefix='/api')

        db.create_all()
        datos_semilla()

    return app


def datos_semilla():
    from .models import Producto, Categoria

    if Producto.query.count() == 0:
        categorias = [
            Categoria(id=1, nombre="Calzado / Ropa"),
            Categoria(id=2, nombre="Bolsos"),
            Categoria(id=3, nombre="Infantil")
        ]
        db.session.bulk_save_objects(categorias)
        db.session.commit()

        productos = [
            Producto(categoria_id=2, nombre="Prada Cleo", descripcion="Bolso de hombro en piel cepillada.",
                     precio=2700.00,
                     imagen="https://cdn-images.farfetch-contents.com/19/92/26/11/19922611_44697099_300.jpg"),
            Producto(categoria_id=1, nombre="Off-White Odsy-1000",
                     descripcion="Zapatillas de suela gruesa con etiquetas.", precio=850.00,
                     imagen="https://cdn-images.farfetch-contents.com/37/05/37/69/37053769_69621918_300.jpg"),
            Producto(categoria_id=3, nombre="Gucci Kids Ace", descripcion="Zapatillas con tribanda Web.",
                     precio=450.00,
                     imagen="https://cdn-images.farfetch-contents.com/33/45/22/40/33452240_65089322_300.jpg"),
            Producto(categoria_id=1, nombre="Amiri MX1", descripcion="Jeans ajustados con paneles de bandana.",
                     precio=1100.00,
                     imagen="https://cdn-images.farfetch-contents.com/32/55/03/23/32550323_62867807_300.jpg")
        ]
        db.session.bulk_save_objects(productos)
        db.session.commit()
