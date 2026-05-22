import click
import asyncio
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from .pipeline import ForensicsPipeline
from .agents.transaction_collector import TransactionCollector

console = Console()

@click.group()
def cli():
    """NFTForensics — Trust, but verify every JPEG."""
    pass

@cli.command()
@click.argument("collection")
def investigate(collection: str):
    """Investigate an NFT collection for wash trading."""
    console.print(Panel(f"[bold violet]NFTForensics[/] — Investigating {collection}..."))
    pipeline = ForensicsPipeline()
    report = asyncio.run(pipeline.investigate_collection(collection))
    
    color_map = {"confirmed": "red", "high": "yellow", "medium": "cyan", "low": "green", "clean": "dim"}
    color = color_map.get(report.suspicion_level, "white")
    
    console.print(f"\n[bold]Target:[/] {report.target}")
    console.print(f"[bold]Suspicion:[/] [{color}]{report.suspicion_level.upper()}[/]")
    console.print(f"[bold]Volume:[/] {report.total_volume_eth:.1f} ETH")
    console.print(f"[bold]Wash %:[/] {report.wash_trade_percentage:.1f}%")
    console.print(f"[bold]Signals:[/] {len(report.wash_trade_signals)}")
    
    if report.wash_trade_signals:
        table = Table(title="Wash Trade Signals")
        table.add_column("Type")
        table.add_column("Description")
        table.add_column("Confidence")
        for s in report.wash_trade_signals[:10]:
            table.add_row(s.signal_type, s.description[:60], f"{s.confidence:.0%}")
        console.print(table)

@cli.command()
@click.argument("wallet")
def wallet(wallet: str):
    """Investigate a wallet for suspicious NFT activity."""
    console.print(Panel(f"[bold violet]NFTForensics[/] — Wallet forensics: {wallet[:16]}..."))
    pipeline = ForensicsPipeline()
    report = asyncio.run(pipeline.investigate_wallet(wallet))
    console.print(f"Suspicion: {report.suspicion_level.upper()}")
    console.print(f"Signals: {len(report.wash_trade_signals)}")
    console.print(f"Summary: {report.summary}")

@cli.command()
def collections():
    """List known NFT collections."""
    collector = TransactionCollector()
    table = Table(title="Tracked Collections")
    table.add_column("Collection")
    for c in collector.SAMPLE_COLLECTIONS:
        table.add_row(c)
    console.print(table)

@cli.command()
def status():
    """System status."""
    from .config import MIMO_API_KEY
    from .db import get_db
    console.print(Panel("[bold violet]NFTForensics Status[/]"))
    console.print(f"  API Key: {\'✅\' if MIMO_API_KEY else \'❌\'}")
    conn = get_db()
    reports = conn.execute("SELECT COUNT(*) as c FROM reports").fetchone()
    console.print(f"  Reports: {reports[\'c\']}")
