import logging
import time

from basics_logging.app import module, math

logger = logging.getLogger(__name__)

file_handler = logging.FileHandler('../../../../lesson 20/lesson_20/basics_logging/example.log')
file_handler.setFormatter(logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s'))
logger.addHandler(file_handler)
logger.setLevel(logging.DEBUG)

logger.info('====== Started: {} ======'.format(int(time.time())))

math.super_sum(10, 20)
module.list_to_dict(['1', 10, None])
math.super_sum(10, 211)

logger.info('====== Finished: {} ======'.format(int(time.time())))
