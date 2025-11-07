from argparse import ArgumentParser
from apparatus.init import python


def configure_parser(parser: ArgumentParser) -> None:
    subparsers = parser.add_subparsers()
    python.configure_parser(subparsers.add_parser("python"))
