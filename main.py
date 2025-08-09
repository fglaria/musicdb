from database import verify_connection
from settings import db_settings

def main():
    verify_connection()
    print("Database connection verified successfully.")

if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print(f"An error occurred: {e}")
