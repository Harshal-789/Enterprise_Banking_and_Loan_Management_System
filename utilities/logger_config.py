import logging
import os


if not os.path.exists("logs"):
    os.mkdir("logs")


application_logger = logging.getLogger("application_logger")
application_logger.setLevel(logging.INFO)

application_handler = logging.FileHandler("logs/application.log")

application_formatter = logging.Formatter(
    "%(asctime)s - %(levelname)s - %(message)s"
)

application_handler.setFormatter(application_formatter)

application_logger.addHandler(application_handler)



exception_logger = logging.getLogger("exception_logger")
exception_logger.setLevel(logging.ERROR)

exception_handler = logging.FileHandler("logs/error.log")

exception_formatter = logging.Formatter(
    "%(asctime)s - %(levelname)s - %(message)s"
)

exception_handler.setFormatter(exception_formatter)

exception_logger.addHandler(exception_handler)