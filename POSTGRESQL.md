1. Local Database Creation (via Terminal)

# On Linux/Mac
psql postgres

# On Windows
psql -U postgres

SQL Commands
# Run these commands inside the psql shell:

-- 1. Create the Database
# CREATE DATABASE my_db_name;

-- 2. Create a dedicated User
# CREATE USER db_user WITH PASSWORD 'postgres123';

-- 3. Grant Permissions
# GRANT ALL PRIVILEGES ON DATABASE my_db_name TO db_user;

-- 4. Connect to the DB to ensure schema access (SQLAlchemy 2.0 requirement)
\c my_db_name
ALTER SCHEMA public OWNER TO db_user;

-- 5. Exit
# \q




2. Docker Setup (Recommended)
If you don't want to install Postgres on your OS, use Docker Compose. Create a docker-compose.yml file:

services:
  db:
    image: postgres:15
    container_name: fastapi_db
    restart: always
    environment:
      POSTGRES_USER: db_user
      POSTGRES_PASSWORD: postgres123
      POSTGRES_DB: my_db_name
    ports:
      - "5432:5432"
    volumes:
      - postgres_data:/var/lib/postgresql/data

volumes:
  postgres_data:



3. Connecting the App
Driver Installation
You must use asyncpg for the asynchronous setup you have in your code.

# pip install asyncpg sqlalchemy pydantic-settings


4. Troubleshooting Checklist
Port Conflict: Ensure no other app is using port 5432.

Host Settings: * Use localhost if running Postgres directly on your computer.

Use the service name (e.g., db) if running both FastAPI and Postgres inside Docker containers.

Async Requirement: Always ensure the prefix is postgresql+asyncpg. Standard postgresql:// will try to use the synchronous psycopg2 driver and will fail with your create_async_engine code.