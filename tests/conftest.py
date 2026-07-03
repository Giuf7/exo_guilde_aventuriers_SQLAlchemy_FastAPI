import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool
from fastapi.testclient import TestClient

from dal.models import Base
from dal.database import get_db_session
from api.app import app

TEST_DATABASE_URL = "sqlite:///:memory:"

engine = create_engine(
	TEST_DATABASE_URL,
	connect_args={"check_same_thread": False},
	poolclass=StaticPool,
)
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


def override_get_db_session():
	db = TestingSessionLocal()
	try:
		yield db
		db.commit()
	except Exception:
		db.rollback()
		raise
	finally:
		db.close()


app.dependency_overrides[get_db_session] = override_get_db_session


@pytest.fixture(autouse=True)
def base_de_donnees_propre():
	"""Recree un schema vierge en SQLite avant chaque test, isole de la
	base de production (MSSQL) configuree dans .env."""
	Base.metadata.create_all(bind=engine)
	yield
	Base.metadata.drop_all(bind=engine)


@pytest.fixture
def client():
	with TestClient(app) as test_client:
		yield test_client
