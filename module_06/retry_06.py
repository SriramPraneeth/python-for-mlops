import random
import time
import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)
def unreliable_function():
    if random.random() < 0.7:
        raise ConnectionError("Connection failed")
    return "Operation successful"


def retry_with_backoff(func, max_attempts=5, delay=1):

    for attempt in range(1, max_attempts + 1):

        try:
            logging.info(f"Attempt {attempt}")
            result = func()
            logging.info("Operation successful")
            return result

        except ConnectionError as e:

            if attempt == max_attempts:
                logging.error("All attempts failed")
                raise

            logging.warning(f"{e}. Retrying in {delay} seconds")

            time.sleep(delay)
            delay *= 2


try:
    result = retry_with_backoff(unreliable_function)
    print(result)

except ConnectionError as e:
    print(f"Operation failed: {e}")