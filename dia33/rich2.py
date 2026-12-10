from rich.console import Console
from rich.table import Table

console = Console()

tabla = Table(title="Alumnos")

tabla.add_column("Nombre", justify="left", style="cyan", no_wrap=True)
tabla.add_column("Edad", justify="right", style="magenta")
tabla.add_column("Nota", justify="left", style="green")

tabla.add_row("Juan", "20", "A")
tabla.add_row("María", "22", "B")
tabla.add_row("Pedro", "19", "C")

console.print(tabla)