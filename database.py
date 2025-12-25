

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-1bf825f377ad410e827df3ee704da434-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NjY2ODExMDksInAiOnsicm9hIjp7Im5zIjpbIjBjZjgwNDNiLTc3NmEtNDk1ZC1iYzkxLWZjZWJlNDc5NGE0MyJdfSwicnciOnsibnMiOlsiMGNmODA0M2ItNzc2YS00OTVkLWJjOTEtZmNlYmU0Nzk0YTQzIl19fSwicmlkIjoiZWYwN2ZiZTMtMDhkZi00ZjQ5LTkyYjktY2RjMzVmNzY5NmExIn0.gXJEJbKmgDeSLSzUxgNU3k4J9UVtHNanE4zEeenmeupvMr4BM33sH2MDFLoQbfYbmgu_KS_qSogKmtu6pcDbCg",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

