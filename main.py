from flask import Flask, request
from flask_sqlalchemy import SQLAlchemy
from flask_restful import Api, reqparse, Resource, fields, marshal_with, abort
from flask_cors import CORS
from sqlalchemy.exc import IntegrityError
from flask_migrate import Migrate

app = Flask(__name__)
CORS(app)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///test.db'
db = SQLAlchemy(app)
migrate = Migrate(app, db)
api = Api(app)
class UserModel(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    password = db.Column(db.String(80), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    fullName = db.Column(db.String(80), nullable=True)
    address = db.Column(db.String(80), nullable=True)
    city = db.Column(db.String(80), nullable=True)
    zipcode = db.Column(db.String(80), nullable=True)
    phone = db.Column(db.String(80), nullable=True)
    role = db.Column(db.String(80), nullable=True)


    def __repr__(self):
        return f"<User {self.username}, {self.password}, {self.id}, {self.email}>"

user_args = reqparse.RequestParser(bundle_errors=True)
user_args.add_argument("username", type=str, required=True, help="username required")
user_args.add_argument("password", type=str, required=True, help="password required")
user_args.add_argument("email", type=str, required=True, help="email required")

user_fields ={
    "id": fields.Integer,
    "username": fields.String,
    "password": fields.String,
    "email": fields.String,
    "fullName": fields.String,
    "address": fields.String,
    "city": fields.String,
    "zipcode": fields.String,
    "phone": fields.String,
    "role": fields.String
}

class Users(Resource):
    @marshal_with(user_fields)
    def get(self):
        users = UserModel.query.all()
        return users

    def post(self):
        args = user_args.parse_args()
        user = UserModel(**args)
        db.session.add(user)
        try:
            db.session.commit()
            users = UserModel.query.all()
            return {
                "message": "User created successfully",
                "users": [u.username for u in users]
            }, 201
        except IntegrityError:
            db.session.rollback()
            app.logger.warning(f"Duplicate registration attempt for {args['email']}")
            return {"message": "User with that email or username already exists"}, 400

api.add_resource(Users, '/api/users/signup')

class User(Resource):
    @marshal_with(user_fields)
    def get(self, id):
        user = UserModel.query.filter_by(id=id).first()
        if not user:
            abort(404, message="User not found")
        return user
api.add_resource(User, '/api/users/<int:id>')



class Login(Resource):
    def post(self):
        data = request.get_json()
        username = data.get('username')
        password = data.get('password')

        user = UserModel.query.filter_by(username=username).first()

        if not user:
            return {"message": "Invalid username or password"}, 401

        # If using plain text passwords:
        if user.password != password:
            return {"message": "Invalid password"}, 401

        # If using hashing (recommended):
        # from werkzeug.security import check_password_hash
        # if not check_password_hash(user.password, password):
        #     return {"message": "Invalid username or password"}, 401

        return {
            "id": user.id,
            "username": user.username,
            "email": user.email,
            "phone": user.phone,
            "fullName": user.fullName,
            "zipcode": user.zipcode,
            "role": user.role,
            "city": user.city,
            "address": user.address,
        }, 200
api.add_resource(Login, '/api/users/login')

class updateUserRole(Resource):
    def post(self, id):
        """Update the role of a specific user."""
        data = request.get_json()
        if not data or 'role' not in data:
            abort(400, message="Missing 'role' field in request body")

        role = data['role']

        user = UserModel.query.filter_by(id=id).first()
        if not user:
            abort(404, message="User not found")

        user.role = role
        db.session.commit()

        return {
            "message": "User role updated successfully",
            "user": {"id": user.id, "role": user.role}
        }
api.add_resource(updateUserRole, '/api/users/<int:id>/updateRole')


class updateUserPhone(Resource):
    def post(self, id):
        """Update the phone of a specific user."""
        data = request.get_json()
        if not data or 'phone' not in data:
            abort(400, message="Missing 'phone' field in request body")

        phone = data['phone']

        user = UserModel.query.filter_by(id=id).first()
        if not user:
            abort(404, message="User not found")

        user.phone = phone
        db.session.commit()

        return {
            "message": "User phone updated successfully",
            "user": {"id": user.id, "phone": user.phone}
        }
api.add_resource(updateUserPhone, '/api/users/<int:id>/updatePhone')

class updateUserFullName(Resource):
    def post(self, id):
        """Update the full name of a specific user."""
        data = request.get_json()
        if not data or 'fullName' not in data:
            abort(400, message="Missing 'fullName' field in request body")

        fullName = data['fullName']

        user = UserModel.query.filter_by(id=id).first()
        if not user:
            abort(404, message="User not found")

        user.fullName = fullName
        db.session.commit()

        return {
            "message": "User fullName updated successfully",
            "user": {"id": user.id, "fullName": user.fullName}
        }


api.add_resource(updateUserFullName, '/api/users/<int:id>/updateFullName')




class updateUserAddress(Resource):
    def post(self, id):
        """Update the full name of a specific user."""
        data = request.get_json()
        if not data or 'address' not in data:
            abort(400, message="Missing 'address' field in request body")

        address = data['address']

        user = UserModel.query.filter_by(id=id).first()
        if not user:
            abort(404, message="User not found")

        user.address = address
        db.session.commit()

        return {
            "message": "User address updated successfully",
            "user": {"id": user.id, "address": user.address}
        }


api.add_resource(updateUserAddress, '/api/users/<int:id>/updateAddress')

class updateUserZipcode(Resource):
    def post(self, id):
        """Update the full name of a specific user."""
        data = request.get_json()
        if not data or 'zipcode' not in data:
            abort(400, message="Missing 'zipcode' field in request body")

        zipcode = data['zipcode']

        user = UserModel.query.filter_by(id=id).first()
        if not user:
            abort(404, message="User not found")

        user.zipcode = zipcode
        db.session.commit()

        return {
            "message": "User zipcode updated successfully",
            "user": {"id": user.id, "zipcode": user.zipcode}
        }


api.add_resource(updateUserZipcode, '/api/users/<int:id>/updateZipcode')

class updateUserCity(Resource):
    def post(self, id):
        """Update the full name of a specific user."""
        data = request.get_json()
        if not data or 'city' not in data:
            abort(400, message="Missing 'city' field in request body")

        city = data['city']

        user = UserModel.query.filter_by(id=id).first()
        if not user:
            abort(404, message="User not found")

        user.city = city
        db.session.commit()

        return {
            "message": "User city updated successfully",
            "user": {"id": user.id, "city": user.city}
        }


api.add_resource(updateUserCity, '/api/users/<int:id>/updateCity')




class ProductModel(db.Model):
    __tablename__ = "product"
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(120), nullable=False)
    description = db.Column(db.String(255))
    price = db.Column(db.Float)

    def __repr__(self):
        return f"<Product {self.name}, {self.price}, {self.id}>"


product_args = reqparse.RequestParser(bundle_errors=True)
product_args.add_argument("name", type=str, required=True, help="name required")
product_args.add_argument("price", type=float, required=True, help="price required")
product_args.add_argument("description", type=str, required=True, help="description required")

product_fields ={
    "id": fields.Integer,
    "name": fields.String,
    "price": fields.Float,
    "description": fields.String,

}


class Products(Resource):
    @marshal_with(product_fields)
    def get(self):
        products = ProductModel.query.all()
        return products

    def post(self):
        args = product_args.parse_args()
        product = ProductModel(**args)

        db.session.add(product)
        db.session.commit()

        return {"message": "Product created successfully", "id": product.id}, 201

api.add_resource(Products, '/api/products')

@app.route('/')
def home():
    return "Hello, Flask!"

if __name__ == '__main__':
    app.run(debug=True)