"""Stalker CLI - OSINT All-in-One Investigation Tool.

Usage:
    stalker search <username> [--exif] [--dork] [--output json|html]
    stalker quick <username>
    stalker exif <path_or_url>
    stalker dork <name> [--categories ...]
    stalker menu
"""

import asyncio
import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE_DIR))

try:
    import click
except ImportError:
    print("Click not installed. Run: pip install click")
    print("Or use the interactive menu: python -m stalker.menu")
    sys.exit(1)


@click.group()
@click.version_option(version="1.0.0", prog_name="stalker")
def cli():
    """Stalker - OSINT All-in-One Investigation Tool."""
    pass


@cli.command()
@click.argument("username")
@click.option("--exif/--no-exif", default=True, help="Enable EXIF metadata extraction")
@click.option("--dork/--no-dork", default=True, help="Enable Google Dork search")
@click.option("--output", "-o", multiple=True, default=["json"], type=click.Choice(["json", "html"]), help="Output formats")
@click.option("--sites", "-s", default=None, type=int, help="Max sites to check")
def search(username, exif, dork, output, sites):
    """Run a full OSINT investigation on a username."""
    from stalker.pipeline import run_investigation, save_report

    async def _run():
        result = await run_investigation(
            username,
            enable_exif=exif,
            enable_dork=dork,
            max_sites=sites,
        )
        if output:
            await save_report(result, formats=list(output))

    asyncio.run(_run())


@cli.command()
@click.argument("username")
def quick(username):
    """Quick username search only."""
    from stalker.pipeline import run_quick_search

    async def _run():
        await run_quick_search(username)

    asyncio.run(_run())


@cli.command()
@click.argument("source")
def exif(source):
    """Extract EXIF metadata from image file or URL."""
    from stalker.pipeline import run_exif_only

    async def _run():
        await run_exif_only(source)

    asyncio.run(_run())


@cli.command()
@click.argument("name")
@click.option("--categories", "-c", multiple=True, help="Dork categories (linkedin, facebook, twitter, github, etc.)")
def dork(name, categories):
    """Search person by name using Google Dork queries."""
    from stalker.pipeline import run_dork_only

    cats = list(categories) if categories else None

    async def _run():
        await run_dork_only(name, cats)

    asyncio.run(_run())


@cli.command()
def menu():
    """Launch interactive menu."""
    from stalker.menu import show_menu
    show_menu()


if __name__ == "__main__":
    cli()
