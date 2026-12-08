from pathlib import Path
import pickle

from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class ModelInput(BaseModel):
    Pregnancies: int
    Glucose: int
    BloodPressure: int    
    SkinThickness: int
    Insulin: int
    BMI: float
    DiabetesPedigreeFunction: float
    Age: int

MODEL_PATH = Path(__file__).resolve().with_name('diabetes_model.pkl')
with MODEL_PATH.open('rb') as model_file:
    model = pickle.load(model_file)


@app.get('/health')
def health():
    return {'status': 'ok', 'service': 'diabetes-api'}

@app.post("/diabetes_prediction")
def diabetes_pred(input_parameters: ModelInput):

    input_list = [
        input_parameters.Pregnancies,
        input_parameters.Glucose,
        input_parameters.BloodPressure,
        input_parameters.SkinThickness,
        input_parameters.Insulin,
        input_parameters.BMI,
        input_parameters.DiabetesPedigreeFunction,
        input_parameters.Age
    ]

    prediction = model.predict([input_list])

    if prediction[0] == 1:
        result = "Diabetic"
    else:
        result = "Not Diabetic"

    return {
        "prediction": int(prediction[0]),
        "result": result
    }
    