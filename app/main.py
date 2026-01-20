from fastapi import FastAPI, Depends
from .auth import verify_api_key, verify_jwt
from .messages import MESSAGES

app = FastAPI()

# -------------------------
# PUBLIC ENDPOINT
# -------------------------
@app.get("/")
def public_root():
    return {"message": "Welcome to the public API!"}

# -------------------------
# PROTECTED BY API KEY
# -------------------------
@app.get("/secret")
def secret_data(auth=Depends(verify_api_key)):
    return {"secret": "This is protected data!"}

# -------------------------
# PROTECTED BY JWT
# -------------------------
@app.get("/messages")
def get_messages(payload=Depends(verify_jwt)):
    role = payload.get("role")
    sub = payload.get("sub")

    if role == "admin":
        return MESSAGES

    return [m for m in MESSAGES if m["user_id"] == sub]