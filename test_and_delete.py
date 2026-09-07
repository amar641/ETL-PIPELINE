from networksecurity.exception.exception import NetworkSecurityException
from networksecurity.logging.logger import logging

from networksecurity.entity.config_entity import (
    DataIngestionConfig,
    TrainingPipelineConfig,
    DataValidationConfig
)

from networksecurity.components.data_ingestion import DataIngestion
from networksecurity.components.data_validation import DataValidation

import sys


if __name__ == '__main__':
    try:
        # Training pipeline config
        trainingpipelineconfig = TrainingPipelineConfig()

        # Data ingestion config
        dataingestionconfig = DataIngestionConfig(
            trainingpipelineconfig
        )

        # Data validation config
        datavalidationconfig = DataValidationConfig(
            trainingpipelineconfig
        )

        # Create DataIngestion object
        data_ingestion = DataIngestion(
            dataingestionconfig
        )

        logging.info("Initiate the data ingestion")

        # Run data ingestion
        dataingestionartifact = (
            data_ingestion.initiate_data_ingestion()
        )

        logging.info("Data Ingestion Completed")

        print(dataingestionartifact)

        # Create DataValidation AFTER ingestion
        data_validation = DataValidation(
            data_ingestion_artifact=dataingestionartifact,
            data_validation_config=datavalidationconfig
        )

        logging.info("Initiate the data validation")

        # Run data validation
        datavalidationartifact = (
            data_validation.initiate_data_validation()
        )

        logging.info("Data Validation Completed")

        print(datavalidationartifact)

    except Exception as e:
        raise NetworkSecurityException(e, sys)