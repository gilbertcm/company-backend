from app.database import database

def create_user(name, email):
    user = {
        "name": name,
        "email": email
    }
    database.append(user)
    
def list_users():
    return database