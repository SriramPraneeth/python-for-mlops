import time
from functools import wraps


def retry(n=3, delay=1):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            for attempt in range(1, n + 1):
                try:
                    return func(*args, **kwargs)

                except Exception as e:
                    print(f" Attempt {attempt} failed with {e}")

                    if attempt == n:
                        raise
                    time.sleep(delay)

        return wrapper

    return decorator


attempt = 0


@retry(n=3, delay=2)
def external_service():
    global attempt
    attempt += 1
    if attempt < 3:
        raise ValueError(" Incorrect Number")
    return "Success"


print(external_service())
