from src.datascienceproject import logger
from src.datascienceproject.pipeline.data_ingestion_pipeline import DataIngestionTrainingPipeline
from src.datascienceproject.pipeline.data_validation_pipeline import DataValidationTrainingPipeline
from src.datascienceproject.pipeline.data_transformation_pipeline import DataTransformationTrainingPipeline
from src.datascienceproject.pipeline.model_trainer_pipeline import ModelTrainingPipeline
from src.datascienceproject.pipeline.model_evaluation_pipeline import ModelEvaluationPipeline

stage_name = "Data Ingestion Stage"
try:
        logger.info(f">>>>>> stage {stage_name} started <<<<<<")
        data_ingestion = DataIngestionTrainingPipeline()
        data_ingestion.initiate_data_ingestion()
        logger.info(f">>>>>> stage {stage_name} completed <<<<<<\n\nx============x")

except Exception as e:
    logger.exception(e)
    raise e

stage_name = "Data Validation Stage"
try:
        logger.info(f">>>>>> stage {stage_name} started <<<<<<")
        data_validation = DataValidationTrainingPipeline()
        data_validation.initiate_data_validation()
        logger.info(f">>>>>> stage {stage_name} completed <<<<<<\n\nx============x")

except Exception as e:
    logger.exception(e)
    raise e

stage_name = "Data Transformation stage"

try:
        logger.info(f">>>>>> stage {stage_name} started <<<<<<")
        data_transformation = DataTransformationTrainingPipeline()
        data_transformation.initiate_data_transformation()
        logger.info(f">>>>>> stage {stage_name} completed <<<<<<\n\nx============x")

except Exception as e:
    logger.exception(e)
    raise e

stage_name = "Model Training stage"

try:
        logger.info(f">>>>>> stage {stage_name} started <<<<<<")
        model_trainer = ModelTrainingPipeline()
        model_trainer.initiate_model_training()
        logger.info(f">>>>>> stage {stage_name} completed <<<<<<\n\nx============x")

except Exception as e:
    logger.exception(e)
    raise e

stage_name = "Model Evaluation stage"

try:
        logger.info(f">>>>>> stage {stage_name} started <<<<<<")
        model_evaluation = ModelEvaluationPipeline()
        model_evaluation.initiate_model_evaluation()
        logger.info(f">>>>>> stage {stage_name} completed <<<<<<\n\nx============x")

except Exception as e:
    logger.exception(e)
    raise e