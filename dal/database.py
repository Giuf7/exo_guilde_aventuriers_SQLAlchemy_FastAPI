import os
from contextlib import contextmanager
from dal.models import Base
from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker
from dotenv import load_dotenv

load_dotenv()

DATABASE_URL = os.getenv(
	"CONNECTION_STRING"
)

engine = create_engine(
	DATABASE_URL,
	echo=False
)

session_local = sessionmaker(autocommit=False ,autoflush=False ,bind=engine)


def init_db(delete=False):
	if delete:
		Base.metadata.drop_all(bind=engine)
		print("[INFO] Toutes les tables ont ete supprimees.")
	Base.metadata.create_all(bind=engine)
	print("[OK] Tables creees / mises a jour.")

def test_connexion():
	try:
		with engine.connect() as conn:
			conn.execute(text("SELECT 1"))
			print("[OK] Connexion etablie a la base de donnees")
			return True
	except Exception as e:
		print(f"[ERREUR] Connexion impossible : {e}")
		return False


@contextmanager
def get_db():
	"""Context manager utilise par les scripts (seed, startup)."""
	db = session_local()
	try:
		yield db
		db.commit()
	except Exception:
		db.rollback()
		raise
	finally:
		db.close()


def get_db_session():
	"""Dependance FastAPI (Depends) : une session par requete."""
	db = session_local()
	try:
		yield db
		db.commit()
	except Exception:
		db.rollback()
		raise
	finally:
		db.close()