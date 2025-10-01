import logging, sys, uuid, time
from loguru import logger

class InterceptHandler(logging.Handler):
    def emit(self, record):
        try:
            level = logger.level(record.levelname).name
        except Exception:
            level = record.levelno
        logger.bind(logger_name=record.name).log(level, record.getMessage())

def setup_logging():
    logger.remove()
    logger.add(
        sys.stdout,
        level="INFO",
        backtrace=False,
        diagnose=False,
        serialize=True,   # JSON logs
        enqueue=True,
    )
    logging.basicConfig(handlers=[InterceptHandler()], level=0)

def with_ctx(job_id: str):
    return logger.bind(job_id=job_id, trace_id=str(uuid.uuid4()))
