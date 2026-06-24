import jwt
from config import settings
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from fastapi import Depends, HTTPException 
from config import settings
bearer_scheme = HTTPBearer()

def verify_token(credentials:HTTPAuthorizationCredentials = Depends(bearer_scheme)):
    token = credentials.credentials

    try:
        payload = jwt.decode(
            token,
            settings.jwt_secret,
            algorithms=settings.jwt_algorithm,
            issuer=settings.jwt_issuer,
            audience=settings.jwt_audience
        )
        return payload
    except jwt.InvalidTokenError:
        raise HTTPException(status_code=401, detail="Invalid token")


