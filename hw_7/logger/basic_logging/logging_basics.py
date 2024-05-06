import logging
import argparse


logging.basicConfig(level=logging.DEBUG,
                    filename="../../../../lesson 20/lesson_20/basics_logging/example.log",
                    format='%(asctime)s %(levelname)s %(filename)s %(message)s'
                    )

logging.debug('This is a debug message')
logging.info('This is an info message')
logging.warning('This is a warning message')
logging.error('This is an error message')
logging.critical('This is a critical message')
