import os
from sqlalchemy.engine import URL
from collections.abc import AsyncIterator
from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker, create_async_engine

# Configures the database URL from environment variables
def get_database_url() -> URL:
    return URL.create(
        drivername="postgresql+psycopg",
        username=os.environ["DB_USER"],
        password=os.environ["DB_PASSWORD"],
        host=os.environ["DB_HOST"],
        port=int(os.environ["DB_PORT"]),
        database=os.environ["DB_NAME"],
    )

# Creates engine once for application process lifetime. Manages connection pool.
engine = create_async_engine(
    get_database_url(),
    pool_pre_ping=True,
)

# Object used to create new database sessions. 
SessionFactory = async_sessionmaker(
    engine,
    expire_on_commit=False,
)

# Async generator function that yields a new database session for each request.
async def get_db_session() -> AsyncIterator[AsyncSession]:
    async with SessionFactory() as session:
        yield session