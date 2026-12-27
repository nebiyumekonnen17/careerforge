"""Small local command line interface for CareerForge."""

import argparse
import json

from .actions import create_request


def main() -> None:
    parser = argparse.ArgumentParser(prog="careerforge")
    subparsers = parser.add_subparsers(dest="command", required=True)

    post = subparsers.add_parser("draft-post", help="Create a review ready post draft")
    post.add_argument("topic")
    post.add_argument("--audience", default="professional network")

    request = subparsers.add_parser("request", help="Create an approval request")
    request.add_argument("action")
    request.add_argument("--service", default="not connected")
    request.add_argument("--text", default="")

    args = parser.parse_args()

    if args.command == "draft-post":
        print(f"Draft topic: {args.topic}")
        print(f"Audience: {args.audience}")
        print("\nWrite the post here, then review it before sharing.")
        return

    action = create_request(
        action=args.action,
        target={"service": args.service},
        payload={"text": args.text},
    )
    print(action.to_json())


if __name__ == "__main__":
    main()
