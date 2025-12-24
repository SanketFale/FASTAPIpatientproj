from fastapi import FastAPI,Path,HTTPException
import json
app = FastAPI()

def load_data():
    try:
        with open("patients.json", "r") as f:
            data = json.load(f)
    except FileNotFoundError:
        data = []
    return data

@app.get("/about")

def about():
    return {'msg':'A fully functional api that mange your patient record'}

@app.get("/view")
def view():
    data=load_data()
    return data

@app.get('/patients/{patient_id}')

def view_patient(patient_id: str =Path(..., description='put patient id',example='P001')):
   #loading data
    data=load_data()
#checking patient ind data or not if yes then dispaly
    if patient_id in data :
        return data[patient_id]
    else:
      raise HTTPException(status_code=404 ,detail='patient not found')

