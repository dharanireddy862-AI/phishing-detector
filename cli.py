import argparse
import sys

from predict import predict_url
from predict_text import predict_text


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="AI Phishing Detector CLI — scan suspicious URLs or text messages."
    )
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument(
        "--url",
        type=str,
        help="URL to analyze for phishing indicators (e.g. http://example.com/login)",
    )
    group.add_argument(
        "--text",
        type=str,
        help="SMS, email, or chat message text to analyze for phishing patterns",
    )
    return parser


def main():
    parser = build_parser()
    args = parser.parse_args()

    try:
        if args.url:
            result = predict_url(args.url)
            print(f"[URL]  {result['url']}")
            print(f"Verdict:    {result['prediction']}")
            print(f"Confidence: {result['confidence']:.2%}")
        elif args.text:
            result = predict_text(args.text)
            print(f"[TEXT] {result['text']}")
            print(f"Verdict:    {result['prediction']}")
            print(f"Confidence: {result['confidence']:.2%}")
    except FileNotFoundError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()