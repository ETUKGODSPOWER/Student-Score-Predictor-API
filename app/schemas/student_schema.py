from pydantic import BaseModel

class student_input(BaseModel):
    study_hours_per_day : float
    attendance_percentage : float
    assignment_completion_percentage: float