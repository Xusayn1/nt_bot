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

def create_tables():
    execute_query(users)
    print("Tables created successfully")