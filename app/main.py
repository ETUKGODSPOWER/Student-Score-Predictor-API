from fastapi import FastAPI
from app.routes.predict import predict_router
from fastapi.middleware.cors import CORSMiddleware
import uvicorn

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get('/')
def home():
    return {'message': 'Student Predictor API is running'}

app.include_router(predict_router, prefix="/V1")
if __name__ == "__main__":
    uvicorn.run(app)   
    