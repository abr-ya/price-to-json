"""Command-line interface for the airport price parser."""

import typer

from airport_price_parser import __version__

app = typer.Typer(
    help="Extract structured airport price list data from PDF documents.",
    no_args_is_help=True,
)


def _version_callback(value: bool) -> None:
    if value:
        typer.echo(f"airport-price-parser {__version__}")
        raise typer.Exit


@app.callback()
def main(
    version: bool = typer.Option(
        False,
        "--version",
        callback=_version_callback,
        is_eager=True,
        help="Show the package version and exit.",
    ),
) -> None:
    """Airport price parser CLI."""


if __name__ == "__main__":
    app()

