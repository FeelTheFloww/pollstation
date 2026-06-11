from fastapi import FastAPI
from database import Base, engine

from controllers import poll_controller, vote_controller, stats_controller

app = FastAPI()

Base.metadata.create_all(bind=engine)

app.include_router(poll_controller.router)
app.include_router(vote_controller.router)
app.include_router(stats_controller.router)
