import uuid

from fastapi import FastAPI

app = FastAPI()


@app.get("/generate-uuid")
def generate_uuid():
    uid = uuid.uuid4()
    return {"uuid": str(uid)}
