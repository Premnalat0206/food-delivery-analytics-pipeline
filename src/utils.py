import os

def check_path_exists(path,logger):
    if os.path.exists(path):
        logger.info(f"File found {path}")
        return True
    else:
        logger.error(f"file not found {path}")
        return False
    
def create_directory(path,logger):
    if not os.path.exists(path):
        os.makedirs(path)
        logger.info(f"Directory Created : {path}")
    else:
        logger.info(f"File already exists : {path}")


