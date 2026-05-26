from fastapi import APIRouter
from app.schemas.student_schema import student_input
import joblib
import numpy as np
import pandas as pd


predict_router = APIRouter()


model = joblib.load(r'app\model\student_model 1.pkl')

reverse_mapping = {
    0 : 'Fail',
    1 : 'Pass',
    2 : 'Distinction'
}



@predict_router.get("/")
def home():
    return{'message': {"Student Predictor API is running"}}

@predict_router.post('/predict')
def predict(data:student_input):
    features= np.array([[
        data.study_hours_per_day,
        data.attendance_percentage,
        data.assignment_completion_percentage 
    ]])

    prediction = model.predict(features)[0].item()
    
    result = reverse_mapping[prediction]
    
    return {
        "prediction" : result
    }