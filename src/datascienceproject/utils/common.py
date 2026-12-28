import os
import yaml
from src.datascienceproject import logger
import json
import joblib
from ensure import ensure_annotations
from box import ConfigBox
from box.exceptions import BoxValueError
from pathlib import Path
from typing import Any

@ensure_annotations
def read_yaml(path_to_yaml: Path) -> ConfigBox:
    """reads yaml file and returns

    Args:
        path_to_yaml (str): path like input

    Raises:
        ValueError: if yaml is empty
        e: empy file
    
    """
    try:
        with open(path_to_yaml) as yaml_file:
            content = yaml.safe_load(yaml_file)
            logger.info(f"yaml_file: {path_to_yaml} loaded successfully")
            return ConfigBox(content)
    except BoxValueError:
        raise ValueError
    except Exception as e:
        raise e
    
@ensure_annotations
def create_directories(path_to_directories: list, verbose=True):

    """create list of directories
    
        Args:
            path_to_directories (list): list of path of directories
            ignore_lo (bool, optional): igoner if multiple dirs is to be created. 
    
        Raises:
            ValueError: if yaml is empty
            e: empy file
        
    """
    for path in path_to_directories:
        os.makedirs(path, exist_ok=True)
        if verbose:
            logger.info(f"Created directory at: {path}")

@ensure_annotations
def save_json(path: Path, data: dict):
    """save json data
    
    Args:
        path (Path): path to json file
        data (dict): data to be saved in json file
        
    """
    with open(path, "w") as f:
        json.dump(data, f, indent=4)

    logger.info(f"json file saved at: {Path}")

@ensure_annotations
def load_json(path: Path) -> ConfigBox:
    """load json file data
    
    Args:
        path (Path): path to json file
    
    Returns:
        Configbox: data as class attributes instead of dict
        
    """
    with open(path) as f:
        content = json.load(f)

    logger.info(f"json file loaded successfully from {Path}")

    return ConfigBox(content)

@ensure_annotations
def save_bin(path: Path, data: Any):
    """save binary file
    
    Args:
        path (Path): path to binary file
        data (Any): data to be saved as binary
        
    """
    joblib.dump(filename=path, value=data)
    logger.info(f"binary file saved at: {Path}")

@ensure_annotations
def load_bin(path: Path) -> Any:
    """load binary data
    
    Args:
        path (Path): path to binary file
    
    Returns:
        Any: object stored in the file
        
    """
    data = joblib.load(path)
    logger.info(f"binary file loaded from: {Path}")
    return data

