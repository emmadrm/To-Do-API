from sqlalchemy.orm import Session
from models.revoked_token import RevokedToken

def add_revoked_token(db: Session, token_hash: str, expires_at):
    revoked_token = RevokedToken(token_hash=token_hash, expires_at=expires_at)
    db.add(revoked_token)
    db.commit()

def is_token_revoked(db: Session, token_hash: str) -> bool:
    return db.query(RevokedToken).filter(RevokedToken.token_hash == token_hash).first() is not None