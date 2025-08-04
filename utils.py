import json
from rich.console import Console
from rich.table import Table
from rich import box

console = Console()

def read_text_file(file_path):
    """Reads a text file and returns its content."""
    try:
        with open(file_path, 'r', encoding='utf-8') as file:
            return file.read()
    except FileNotFoundError:
        console.print(f"[red]Error: File '{file_path}' not found![/red]")
        return None
    except Exception as e:
        console.print(f"[red]Error reading file: {e}[/red]")
        return None

def save_report(data, filename="report.json"):
    """Saves analysis report as JSON or TXT."""
    try:
        if filename.endswith('.json'):
            with open(filename, 'w') as f:
                json.dump(data, f, indent=4)
        else:
            with open(filename, 'w') as f:
                f.write(format_report_text(data))
        console.print(f"[green]✓ Report saved to '{filename}'[/green]")
    except Exception as e:
        console.print(f"[red]Error saving report: {e}[/red]")

def format_report_text(data):
    """Formats analysis data into readable text."""
    report = []
    report.append("🔍 ShadowSearch Report")
    report.append("---------------------")

    if 'skills' in data:
        report.append(f"✅ Inferred Skills: {', '.join(data['skills'])}")
    if 'missing_skills' in data and data['missing_skills']:
        report.append(f"❌ Missing Skills: {', '.join(data['missing_skills'])}")
    if 'confidence' in data:
        report.append(f"📊 Confidence Score: {data['confidence']}/100")

    return '\n'.join(report)

def display_rich_table(title, data_dict):
    """Displays data in a pretty Rich table."""
    table = Table(title=title, box=box.ROUNDED)

    table.add_column("Key", style="cyan")
    table.add_column("Value", style="magenta")

    for key, value in data_dict.items():
        if isinstance(value, list):
            value = ', '.join(value)
        table.add_row(key, str(value))

    console.print(table)