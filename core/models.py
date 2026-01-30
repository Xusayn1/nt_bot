from core.db_settings import execute_query

users = """
        CREATE TABLE IF NOT EXISTS users
        (
            id           BIGSERIAL PRIMARY KEY,
            chat_id      BIGINT UNIQUE      NOT NULL,
            username     VARCHAR(255),
            full_name    VARCHAR(255)       NOT NULL,
            language     VARCHAR(2)         NOT NULL DEFAULT 'uz',
            phone_number VARCHAR(13) UNIQUE NOT NULL,
            longitude    VARCHAR(64)        NOT NULL,
            latitude     VARCHAR(64)        NOT NULL,
            created_at   TIMESTAMP                   DEFAULT CURRENT_TIMESTAMP,
            student_id   BIGINT

        ) \
        """

courses = """
    CREATE TABLE courses (
        id SERIAL PRIMARY KEY,
        name TEXT NOT NULL,
        description TEXT NOT NULL
    );
"""

branches = """
    CREATE TABLE branches (
        id SERIAL PRIMARY KEY,
        name TEXT NOT NULL,
        phone TEXT NOT NULL
);
"""

def create_tables():
    execute_query(users)
    execute_query(courses)
    execute_query(branches)
    print("Tables created successfully")