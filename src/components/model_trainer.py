import os
import sys
from dataclasses import dataclass

from catboost import CatBoostRegressor
from sklearn.ensemble import (
    AdaBoostRegressor,
    RandomForestRegressor,
    GradientBoostingRegressor)
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score
from sklearn.neighbors import KNeighborsRegressor
from sklearn.tree import DecisionTreeRegressor
from xgboost import XGBRegressor

from src.exeption import CustomException
from src.logger import logging
from src.utils import evaluate_models, save_object

@dataclass
class ModelTrainerConfig:
    trained_model_file_path = os.path.join('artifacts','model.pkl')
class ModelTrainer:
    def __init__(self):
        self.model_trainer_config = ModelTrainerConfig()
    def initiate_model_trainer(self,train_array,test_array):
        try:
            logging.info("split trainig and test input")
            X_train,y_train,X_test,y_test=(
                train_array[:,:-1],
                train_array[:,-1],
                test_array[:,:-1],
                test_array[:,-1],
            )
            models = {
                "random forest" : RandomForestRegressor(),
                "decision tree" : DecisionTreeRegressor(),
                "gradient boosting" : GradientBoostingRegressor(),
                "linear regression" : LinearRegression(),
                "k neighbour classifier" : KNeighborsRegressor(),
                "xgb classifier" : XGBRegressor(),
                "catboosting classifier" : CatBoostRegressor(verbose=False),
                "adaboost classifier" : AdaBoostRegressor()
                }
            params = {
                "random forest": {
                    "n_estimators": [64, 128],
                    "max_depth": [None, 8, 16]
                },
                "decision tree": {
                    "max_depth": [None, 5, 10]
                },
                "gradient boosting": {
                    "n_estimators": [64, 128],
                    "learning_rate": [0.05, 0.1]
                },
                "linear regression": {},
                "k neighbour classifier": {
                    "n_neighbors": [3, 5, 7]
                },
                "xgb classifier": {
                    "n_estimators": [64, 128],
                    "learning_rate": [0.05, 0.1],
                    "max_depth": [3, 5]
                },
                "catboosting classifier": {
                    "iterations": [64, 128],
                    "learning_rate": [0.05, 0.1],
                    "depth": [4, 6]
                },
                "adaboost classifier": {
                    "n_estimators": [64, 128],
                    "learning_rate": [0.05, 0.1]
                }
            }
            model_report : dict = evaluate_models(
                X_train=X_train,
                X_test=X_test,
                y_train=y_train,
                y_test=y_test,
                models=models,
                param=params
            )
            
            ## To get best model score from dict
            
            best_model_score = max(sorted(model_report.values()))

            ## To get best model name from dict

            best_model_name = list(model_report.keys())[
                list(model_report.values()).index(best_model_score)
            ]

            best_model = models[best_model_name]

            if best_model_score<0.6:
                raise CustomException("No best model found")
            logging.info(f"Best found model on both training and testing dataset")

            save_object(
                file_path=self.model_trainer_config.trained_model_file_path,
                obj=best_model
            )

            predicted=best_model.predict(X_test)

            r2_square = r2_score(y_test, predicted)
            return r2_square
            



            
        except Exception as e:
            raise CustomException(e,sys)            