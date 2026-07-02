import logging


class LevelFormatter(logging.Formatter):
    """Formatter that changes output depending on log level."""

    FORMATS = {
        logging.DEBUG: '%(asctime)s %(levelname)s %(message)s',
        logging.INFO: '%(asctime)s %(levelname)s %(message)s',
        logging.WARNING: '%(asctime)s %(levelname)s %(pathname)s %(message)s',
        logging.ERROR: '%(asctime)s %(levelname)s %(pathname)s %(message)s %(exc_info)s',
        logging.CRITICAL: '%(asctime)s %(levelname)s %(pathname)s %(message)s %(exc_info)s',
    }

    def format(self, record):
        log_format = self.FORMATS.get(record.levelno, self.FORMATS[logging.DEBUG])
        formatter = logging.Formatter(log_format)
        return formatter.format(record)
