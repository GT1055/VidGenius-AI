"""
VidGenius AI - Database Configuration
"""

from sqlalchemy import create_engine, MetaData, text
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool
import logging

from .config import settings

logger = logging.getLogger(__name__)


def create_database_if_not_exists():
    """Create the database file if it doesn't exist (for SQLite)"""
    try:
        if settings.DATABASE_URL.startswith("sqlite"):
            # For SQLite, the database file is created automatically
            logger.info("Using SQLite database - file will be created automatically")
        else:
            # For PostgreSQL (production)
            postgres_url = settings.DATABASE_URL.replace('/vidgenius', '/postgres')
            temp_engine = create_engine(postgres_url, isolation_level='AUTOCOMMIT')

            with temp_engine.connect() as conn:
                # Check if vidgenius database exists
                result = conn.execute(text("SELECT datname FROM pg_database WHERE datname = 'vidgenius'"))
                if not result.fetchone():
                    logger.info("Creating vidgenius database...")
                    conn.execute(text("CREATE DATABASE vidgenius"))
                    logger.info("Database 'vidgenius' created successfully!")
                else:
                    logger.info("Database 'vidgenius' already exists")

            temp_engine.dispose()

    except Exception as e:
        logger.error(f"Error creating database: {e}")
        # Continue anyway, maybe the database exists


# Create database if needed
create_database_if_not_exists()

# Create database engine
database_url = settings.DATABASE_URL
if not settings.DATABASE_URL.startswith("sqlite"):
    database_url = settings.DATABASE_URL.replace('/postgres', '/vidgenius')
engine = create_engine(
    database_url,
    poolclass=StaticPool,
    connect_args={
        "check_same_thread": False
    } if "sqlite" in database_url else {},
    echo=settings.DEBUG
)

# Create session factory
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Create base class for models
Base = declarative_base()

# Metadata
metadata = MetaData()


async def create_tables():
    """Create all database tables"""
    Base.metadata.create_all(bind=engine)


def get_db():
    """Database dependency"""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()