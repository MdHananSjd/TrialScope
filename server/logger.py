import logging

def setup_logger(name="TrialScope"):
    logger = logging.getLogger(name)
    logger.setLevel(logging.DEBUG)