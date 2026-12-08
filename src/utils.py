# let's say i wnt to read my data from databse i can probably create my mongo client like 
# mongo db client over here if i want to save my model in the cloud i can save my model into
# the cloud i can write my code here and in utils code i will try to call it inside components
import os
import sys
import numpy as np
import pandas as pd
import dill
from src.exeption import CustomException
def save_object(file_path, obj):
    try:
        dir_path = os.path.dirname(file_path)
        os.makedirs(dir_path, exist_ok = True)
        with open(file_path, "wb") as file_obj:
            dill.dump(obj, file_obj)
    except Exception as e:
        raise CustomException(e, sys)
