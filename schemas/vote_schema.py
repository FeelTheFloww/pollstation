from pydantic import BaseModel, Field

class VoteCreate(BaseModel):
    option_id: int = Field(description="Identifiant de l'option choisie", examples=[1])
    voter_token: str = Field(description="Token anonyme généré par le client", min_length=1, examples=["a3f1c2d4-1234-5678-9abc-def012345678"])

class VoteResponse(BaseModel):
    id: int
    poll_id: int
    option_id: int
    model_config = {"from_attributes": True}
