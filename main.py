import os
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Any, Dict, List

from database import create_document, get_documents
from schemas import Ingredient, Solvent, Formula, Batch

from bson import ObjectId

app = FastAPI(title="Perfume Lab API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


def serialize_doc(doc: Dict[str, Any]) -> Dict[str, Any]:
    out = {}
    for k, v in doc.items():
        if isinstance(v, ObjectId):
            out[k] = str(v)
        else:
            out[k] = v
    return out


@app.get("/")
def read_root():
    return {"message": "Perfume Lab API is running"}


@app.get("/api/hello")
def hello():
    return {"message": "Hello from the backend API!"}


@app.get("/test")
def test_database():
    """Test endpoint to check if database is available and accessible"""
    response = {
        "backend": "✅ Running",
        "database": "❌ Not Available",
        "database_url": None,
        "database_name": None,
        "connection_status": "Not Connected",
        "collections": []
    }

    try:
        from database import db

        if db is not None:
            response["database"] = "✅ Available"
            response["database_url"] = "✅ Configured"
            response["database_name"] = db.name if hasattr(db, 'name') else "✅ Connected"
            response["connection_status"] = "Connected"

            try:
                collections = db.list_collection_names()
                response["collections"] = collections[:10]
                response["database"] = "✅ Connected & Working"
            except Exception as e:
                response["database"] = f"⚠️  Connected but Error: {str(e)[:50]}"
        else:
            response["database"] = "⚠️  Available but not initialized"

    except ImportError:
        response["database"] = "❌ Database module not found (run enable-database first)"
    except Exception as e:
        response["database"] = f"❌ Error: {str(e)[:50]}"

    import os as _os
    response["database_url"] = "✅ Set" if _os.getenv("DATABASE_URL") else "❌ Not Set"
    response["database_name"] = "✅ Set" if _os.getenv("DATABASE_NAME") else "❌ Not Set"

    return response


# Generic list endpoint helper
async def list_collection(collection_name: str) -> List[Dict[str, Any]]:
    docs = get_documents(collection_name)
    return [serialize_doc(d) for d in docs]


# Ingredient endpoints
@app.get("/api/ingredient")
async def list_ingredients():
    return await list_collection("ingredient")


@app.post("/api/ingredient")
async def create_ingredient(payload: Ingredient):
    inserted_id = create_document("ingredient", payload)
    return {"inserted_id": inserted_id}


# Solvent endpoints
@app.get("/api/solvent")
async def list_solvers():
    return await list_collection("solvent")


@app.post("/api/solvent")
async def create_solvent(payload: Solvent):
    inserted_id = create_document("solvent", payload)
    return {"inserted_id": inserted_id}


# Formula endpoints
@app.get("/api/formula")
async def list_formulas():
    return await list_collection("formula")


@app.post("/api/formula")
async def create_formula(payload: Formula):
    inserted_id = create_document("formula", payload)
    return {"inserted_id": inserted_id}


# Batch endpoints
@app.get("/api/batch")
async def list_batches():
    return await list_collection("batch")


@app.post("/api/batch")
async def create_batch(payload: Batch):
    inserted_id = create_document("batch", payload)
    return {"inserted_id": inserted_id}


if __name__ == "__main__":
    import uvicorn
    port = int(os.getenv("PORT", 8000))
    uvicorn.run(app, host="0.0.0.0", port=port)
