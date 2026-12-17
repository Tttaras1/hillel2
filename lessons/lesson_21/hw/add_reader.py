"""Connect to PostgreSQL and add one reader to the library database."""

import getpass

import psycopg


def main() -> None:
    host = input("PostgreSQL host [localhost]: ").strip() or "localhost"
    port_input = input("PostgreSQL port [5432]: ").strip() or "5432"
    database = input("Database name [postgres]: ").strip() or "postgres"
    database_user = input("Database user [taras]: ").strip() or "taras"
    database_password = getpass.getpass(
        "Database password (press Enter if empty): "
    )

    first_name = input("First name: ").strip()
    last_name = input("Last name: ").strip()
    email = input("Email (optional): ").strip() or None

    if not first_name or not last_name:
        print("First name and last name are required.")
        return

    connection_settings = {
        "host": host,
        "port": int(port_input),
        "dbname": database,
        "user": database_user,
        "password": database_password,
    }

    try:
        with psycopg.connect(**connection_settings) as connection:
            with connection.cursor() as cursor:
                cursor.execute(
                    """
                    INSERT INTO readers (first_name, last_name, email)
                    VALUES (%s, %s, %s)
                    RETURNING id
                    """,
                    (first_name, last_name, email),
                )
                reader_id = cursor.fetchone()[0]
    except psycopg.Error as error:
        print(f"PostgreSQL operation failed: {error}")
        return

    print(f"Reader added successfully. New reader ID: {reader_id}")


if __name__ == "__main__":
    main()
