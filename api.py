from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI()

claims = []
processed_claim_ids = set()


class Claim(BaseModel):
    claim_id: str
    student_id: str
    project: str
    amount: float = Field(gt=0, allow_inf_nan=False)
    receipt_reference: str = ""


@app.post("/claims")
def create_claim(claim: Claim):

    if claim.claim_id in processed_claim_ids:
        status = "DUPLICATE CLAIM"

    elif claim.receipt_reference.strip() == "":
        status = "RETURN TO STUDENT"

    else:
        status = "READY FOR REVIEW"
        processed_claim_ids.add(claim.claim_id)

    record = claim.model_dump()
    record["status"] = status

    claims.append(record)

    return record


@app.get("/claims")
def list_claims():
    return claims