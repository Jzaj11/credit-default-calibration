from pathlib import Path
import yaml
import random
import numpy as np
import pandas as pd


def load_config(config_path: Path ):
    """
    Load configuration from a YAML file.
    Args:
        config_path (Path): Path to the configuration file.
    Returns:
        dict:Dictionary with project configuration parameters.
        """
    with open(config_path, "r", encoding="utf-8") as file:
        config = yaml.safe_load(file)
    return config

def set_seed(seed: int):
    """
    Set the random seed for reproducibility.

    Args:
        seed (int): The seed value to set.
    """
 
    random.seed(seed)
    np.random.seed(seed)

def get_data_path(config:dict, project_root:Path, directory: str):
    """ Return an absolute path to the data directory specified in the configuration.
    
    Args:
        config (dict): Configuration dictionary containing the data directory path.
        project_root (Path): Path to the root of the project.
        directory (str): Key in the configuration dictionary for the desired data directory."""
    relative_path = config["data"][directory]
    return project_root / relative_path


def find_project_root(start_path=None):
    """
    Znajduje katalog główny projektu na podstawie folderu src.
    """

    current_path = (
        Path(start_path).resolve()
        if start_path is not None
        else Path.cwd().resolve()
    )

    project_root = next(
        (
            path for path in [current_path, *current_path.parents]
            if (path / "src").is_dir()
        ),
        None
    )

    if project_root is None:
        raise FileNotFoundError(
            "Nie znaleziono katalogu głównego projektu."
        )

    return project_root


def load_project_config(start_path=None):
    """
    Lokalizuje projekt i wczytuje jego konfigurację.

    Zwraca:
    - project_root: ścieżka do katalogu głównego projektu.
    - config: słownik z konfiguracją projektu.
    """

    project_root = find_project_root(start_path)
    config_path = project_root / "config.yaml"
    config = load_config(config_path)

    return project_root, config


def load_interim_data(config, project_root):
    """
    Wczytuje zbiór danych pośrednich z pliku CSV.
    """

    interim_data_path = get_data_path(
        config,
        project_root,
        "interim_dir"
    )

    data_file = interim_data_path / "credit_default_data.csv"

    if not data_file.exists():
        raise FileNotFoundError(
            "Nie znaleziono pliku credit_default_data.csv. "
            "Najpierw uruchom notebook 00."
        )

    return pd.read_csv(data_file)


def load_processed_data(config, project_root, filename):
    """
    Wczytuje wskazany plik CSV z katalogu przygotowanych danych.
    """

    processed_data_path = get_data_path(
        config,
        project_root,
        "processed_dir"
    )

    data_file = processed_data_path / filename

    if not data_file.exists():
        raise FileNotFoundError(
            f"Nie znaleziono pliku: {filename}"
        )

    return pd.read_csv(data_file)
