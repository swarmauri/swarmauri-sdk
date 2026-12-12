from swarmauri_retry_http import retry_on_status_codes


@retry_on_status_codes([429], max_retries=2, retry_delay=0)
def fetch():
    return "ready"


assert fetch() == "ready"
