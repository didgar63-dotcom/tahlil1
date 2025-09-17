from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app import settings
from app.api import router as api_router
app = FastAPI(title='Didgar API', version='0.1')
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS if settings.CORS_ORIGINS != ['*'] else ['*'],
    allow_credentials=True,
    allow_methods=['*'],
    allow_headers=['*'],
)
app.include_router(api_router, prefix='/v1')
@app.get('/')
async def root():
    return {'message': 'Didgar API'}
