from app.database import database

def is_valid_email(email):
    return "@" in email and "." in email

def create_user(name, email):
    
    if not is_valid_email(email):
        raise ValueError("Email inválido")
    
    user = {
        "name": name,
        "email": email
    }
    database.append(user)
    
def list_users():
    return database