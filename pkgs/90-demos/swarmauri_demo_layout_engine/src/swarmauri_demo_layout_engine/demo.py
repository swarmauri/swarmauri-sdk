"""Launch one layout on the loopback interface."""

import argparse
import uvicorn

APPS = {
    "simple": "simple_demo",
    "events": "events_demo",
    "crud": "crud_dashboard",
    "mpa": "mpa_dashboard",
}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("scenario", choices=APPS)
    parser.add_argument("--port", type=int, default=8000)
    args = parser.parse_args()
    target = f"{__package__}.{APPS[args.scenario]}.server:app"
    uvicorn.run(target, host="127.0.0.1", port=args.port)
