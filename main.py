from app.users import create_user, list_user

def main():
    create_user("Gilbert", "gilbertcm139@gmail.com")
    create_user("Ana", "ana@email.com")
    
    users = list_user()
    print(users)
    
if __name__ == "__main__":
    main()