from getpass import getpass

from pwdlib import PasswordHash
from sqlalchemy import select

from app.database import Base, SessionLocal, engine
from app.models import User


def main():
    username = input("Username: ").strip()
    password = getpass("Password: ")
    confirmation = getpass("Confirm password: ")

    if not username or not password:
        print("Username and password cannot be empty.")
        return

    if password != confirmation:
        print("Passwords do not match.")
        return

    Base.metadata.create_all(bind=engine)

    with SessionLocal() as db:
        existing_user = db.scalar(
            select(User).where(User.username == username)
        )

        if existing_user:
            print("User already exists.")
            return

        password_hash = PasswordHash.recommended().hash(password)
        db.add(User(username=username, password_hash=password_hash))
        db.commit()

    print("User created.")


if __name__ == "__main__":
    main()