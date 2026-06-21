from fastapi import FastAPI
from strawberry.fastapi import GraphQLRouter
from schema import schema
from . import base_datos
from . import models
from fastapi.middleware.cors import CORSMiddleware

models.Base.metadata.create_all(bind=base_datos.engine)

app = FastAPI()

app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])

graphql_app = GraphQLRouter(schema)
app.include_router(graphql_app, prefix="/graphql")