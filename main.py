from src.datascienceproject import logger
from src.datascienceproject.pipeline.data_ingestion_pipeline import DataIngestionTrainingPipeline

stage_name = "Data Ingestion Stage"
try:
        logger.info(f">>>>>> stage {stage_name} started <<<<<<")
        data_ingestion = DataIngestionTrainingPipeline()
        data_ingestion.initiate_data_ingestion()
        logger.info(f">>>>>> stage {stage_name} completed <<<<<< \n\nx============x")

except Exception as e:
    logger.exception(e)
    raise e