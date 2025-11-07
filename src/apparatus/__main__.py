from argparse import ArgumentParser, Namespace
from apparatus import init
import sys


def create_parser() -> ArgumentParser:
    parser = ArgumentParser()
    subparsers = parser.add_subparsers()
    init.configure_parser(subparsers.add_parser("init"))
    return parser


def main():
    parser = create_parser()
    args, extra = parser.parse_known_args()
    if hasattr(args, "run"):
        args.run(args, extra)
    else:
        parser.print_usage()
        sys.exit(1)


if __name__ == "__main__":
    main()
