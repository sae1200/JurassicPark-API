from dino_database import seed_dinos, initialize_database, get_all_dinos, get_all_users
from services.auth_service import seed_users, verify_password

def seed_database():
    """ Completely clears and re-seeds the database """
    initialize_database()
    seed_dinos()
    seed_users()

    print("======== Dinos ========")
    dinos = get_all_dinos()
    for dino in dinos:
        print(dino)
    print("======== Users ========")
    users = get_all_users()
    for user in users:
        print(user)
        #verify = verify_password("pass1", user["uPassHash"])
        #print(f"Testing verification on (pass1) {verify}")


if __name__ == "__main__":
    seed_database()