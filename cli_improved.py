#!/usr/bin/env python3
"""
ICU Patient Management System - Improved CLI Interface
Enhanced with Rich and Tabulate for better visual formatting
"""

from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich.text import Text
from rich.prompt import Prompt, Confirm
from rich import print as rprint
from rich.syntax import Syntax
from datetime import datetime
import icu_manager
from config import config

console = Console()

def display_header():
    """Display application header with styling."""
    title = Text("ICU Patient Management System", style="bold magenta")
    console.print(Panel(title, expand=False, border_style="cyan"))

def display_menu():
    """Display interactive menu."""
    menu_items = [
        "[1] Add Patient",
        "[2] Add Vitals",
        "[3] Add Medication",
        "[4] List Patients",
        "[5] View Patient Vitals",
        "[6] View Critical Alerts",
        "[7] View Logs",
        "[0] Exit",
    ]
    
    menu_text = "\n".join(menu_items)
    console.print(Panel(menu_text, title="Menu", border_style="green"))

def add_patient_interactive():
    """Interactive patient addition with validation."""
    console.print("\n[bold cyan]Add New Patient[/bold cyan]")
    try:
        name = Prompt.ask("Patient name")
        age = Prompt.ask("Age", default="0")
        room = Prompt.ask("Room number")
        
        patient_id = icu_manager.add_patient(name, age, room)
        
        success_msg = Text(f"✓ Patient added successfully with ID: {patient_id}", style="bold green")
        console.print(Panel(success_msg, border_style="green"))
        
    except ValueError as e:
        error_msg = Text(f"✗ Input error: {e}", style="bold red")
        console.print(Panel(error_msg, border_style="red"))
    except Exception as e:
        error_msg = Text(f"✗ Error: {e}", style="bold red")
        console.print(Panel(error_msg, border_style="red"))

def add_vitals_interactive():
    """Interactive vitals entry with validation."""
    console.print("\n[bold cyan]Add Vital Signs[/bold cyan]")
    try:
        patient_id = Prompt.ask("Patient ID")
        heart_rate = Prompt.ask("Heart Rate (bpm)")
        blood_pressure = Prompt.ask("Blood Pressure (e.g., 120/80)")
        temperature = Prompt.ask("Temperature (°C)")
        oxygen_sat = Prompt.ask("Oxygen Saturation (%)")
        respiratory_rate = Prompt.ask("Respiratory Rate (breaths/min)")
        
        icu_manager.add_vitals(patient_id, heart_rate, blood_pressure, temperature, oxygen_sat, respiratory_rate)
        
        success_msg = Text("✓ Vital signs recorded successfully", style="bold green")
        console.print(Panel(success_msg, border_style="green"))
        
    except ValueError as e:
        error_msg = Text(f"✗ Input error: {e}", style="bold red")
        console.print(Panel(error_msg, border_style="red"))
    except Exception as e:
        error_msg = Text(f"✗ Error: {e}", style="bold red")
        console.print(Panel(error_msg, border_style="red"))

def add_medication_interactive():
    """Interactive medication entry."""
    console.print("\n[bold cyan]Add Medication[/bold cyan]")
    try:
        patient_id = Prompt.ask("Patient ID")
        medication = Prompt.ask("Medication name")
        dosage = Prompt.ask("Dosage")
        admin_by = Prompt.ask("Administered by")
        notes = Prompt.ask("Notes (optional)", default="")
        
        icu_manager.add_medication(patient_id, medication, dosage, admin_by, notes)
        
        success_msg = Text("✓ Medication recorded successfully", style="bold green")
        console.print(Panel(success_msg, border_style="green"))
        
    except ValueError as e:
        error_msg = Text(f"✗ Input error: {e}", style="bold red")
        console.print(Panel(error_msg, border_style="red"))
    except Exception as e:
        error_msg = Text(f"✗ Error: {e}", style="bold red")
        console.print(Panel(error_msg, border_style="red"))

def list_patients():
    """Display all patients in a formatted table."""
    console.print("\n[bold cyan]Patient List[/bold cyan]")
    try:
        patients = icu_manager.get_patients()
        
        if not patients:
            console.print("[yellow]No patients found[/yellow]")
            return
        
        table = Table(title="All Patients", border_style="cyan")
        table.add_column("ID", style="magenta", no_wrap=True)
        table.add_column("Name", style="cyan")
        table.add_column("Age", justify="right", style="green")
        table.add_column("Room", style="yellow")
        table.add_column("Admission Date", style="blue")
        
        for patient in patients:
            admission_date = patient[3][:10] if len(patient[3]) >= 10 else patient[3]
            table.add_row(
                str(patient[0]),
                patient[1],
                str(patient[2]),
                patient[4],
                admission_date
            )
        
        console.print(table)
        
    except Exception as e:
        error_msg = Text(f"✗ Error: {e}", style="bold red")
        console.print(Panel(error_msg, border_style="red"))

def view_patient_vitals():
    """Display vitals for a specific patient."""
    console.print("\n[bold cyan]View Patient Vitals[/bold cyan]")
    try:
        patient_id = Prompt.ask("Patient ID")
        vitals = icu_manager.get_vitals(patient_id)
        
        if not vitals:
            console.print("[yellow]No vitals recorded for this patient[/yellow]")
            return
        
        table = Table(title=f"Vitals - Patient {patient_id}", border_style="cyan")
        table.add_column("ID", style="magenta", no_wrap=True)
        table.add_column("Patient ID", style="cyan")
        table.add_column("Timestamp", style="yellow")
        table.add_column("Heart Rate", justify="right", style="green")
        table.add_column("Blood Pressure", style="blue")
        table.add_column("Temperature", style="cyan")
        table.add_column("O₂ Saturation", justify="right", style="green")
        table.add_column("Respiratory Rate", justify="right", style="green")
        
        for vital in vitals:
            timestamp = vital[2][:16] if len(vital[2]) >= 16 else vital[2]
            
            o2_style = "red" if vital[5] < 90 else "green"
            hr_style = "red" if vital[3] > 120 else "green"
            
            table.add_row(
                str(vital[0]),
                str(vital[1]),
                timestamp,
                str(vital[3]),
                str(vital[4]),
                f"{vital[6]}°C",
                f"[{o2_style}]{vital[5]}%[/{o2_style}]",
                str(vital[7])
            )
        
        console.print(table)
        
    except ValueError as e:
        error_msg = Text(f"✗ Input error: {e}", style="bold red")
        console.print(Panel(error_msg, border_style="red"))
    except Exception as e:
        error_msg = Text(f"✗ Error: {e}", style="bold red")
        console.print(Panel(error_msg, border_style="red"))

def view_critical_alerts():
    """Display critical alerts with highlighting."""
    console.print("\n[bold cyan]Critical Alerts[/bold cyan]")
    try:
        alerts = icu_manager.critical_alerts()
        
        if not alerts:
            success_msg = Text("✓ No critical alerts detected", style="bold green")
            console.print(Panel(success_msg, border_style="green"))
            return
        
        table = Table(title="Critical Conditions Detected", border_style="red")
        table.add_column("Patient Name", style="red", no_wrap=True)
        table.add_column("O₂ Saturation", justify="right", style="red")
        table.add_column("Heart Rate", justify="right", style="red")
        table.add_column("Timestamp", style="yellow")
        
        for alert in alerts:
            timestamp = alert[3][:16] if len(alert[3]) >= 16 else alert[3]
            table.add_row(
                alert[0],
                f"[bold red]{alert[1]}%[/bold red]",
                f"[bold red]{alert[2]} bpm[/bold red]",
                timestamp
            )
        
        console.print(table)
        
    except Exception as e:
        error_msg = Text(f"✗ Error: {e}", style="bold red")
        console.print(Panel(error_msg, border_style="red"))

def view_logs():
    """Display recent logs."""
    console.print("\n[bold cyan]Recent Activity Logs[/bold cyan]")
    try:
        import sqlite3
        conn = icu_manager.connect_db()
        cur = conn.execute(
            'SELECT action, details, timestamp FROM logs ORDER BY timestamp DESC LIMIT 20'
        )
        logs = cur.fetchall()
        conn.close()
        
        if not logs:
            console.print("[yellow]No logs available[/yellow]")
            return
        
        table = Table(title="Last 20 Actions", border_style="cyan")
        table.add_column("Action", style="magenta", no_wrap=True)
        table.add_column("Details", style="cyan")
        table.add_column("Timestamp", style="yellow")
        
        for log in logs:
            timestamp = log[2][:19] if len(log[2]) >= 19 else log[2]
            table.add_row(
                log[0],
                log[1][:50],
                timestamp
            )
        
        console.print(table)
        
    except Exception as e:
        error_msg = Text(f"✗ Error: {e}", style="bold red")
        console.print(Panel(error_msg, border_style="red"))

def cli_main():
    """Main CLI loop with improved interface."""
    try:
        icu_manager.create_tables()
    except Exception as e:
        error_msg = Text(f"✗ Failed to initialize database: {e}", style="bold red")
        console.print(Panel(error_msg, border_style="red"))
        return
    
    while True:
        display_header()
        display_menu()
        
        try:
            choice = Prompt.ask("Select option")
            
            if choice == "1":
                add_patient_interactive()
            elif choice == "2":
                add_vitals_interactive()
            elif choice == "3":
                add_medication_interactive()
            elif choice == "4":
                list_patients()
            elif choice == "5":
                view_patient_vitals()
            elif choice == "6":
                view_critical_alerts()
            elif choice == "7":
                view_logs()
            elif choice == "0":
                if Confirm.ask("Are you sure you want to exit?", default=False):
                    console.print("[bold green]Goodbye! 👋[/bold green]")
                    break
            else:
                console.print("[yellow]Invalid option. Please try again.[/yellow]")
            
            input("\nPress Enter to continue...")
            
        except KeyboardInterrupt:
            if Confirm.ask("\nExit application?", default=False):
                console.print("[bold green]Goodbye! 👋[/bold green]")
                break
        except Exception as e:
            error_msg = Text(f"✗ Unexpected error: {e}", style="bold red")
            console.print(Panel(error_msg, border_style="red"))


if __name__ == '__main__':
    console.clear() if config.CLI_AUTO_CLEAR else None
    console.print(f"\n[bold cyan]ICU Patient Management System - CLI[/bold cyan]")
    console.print(f"[dim]Database: {config.DB_FILE}[/dim]")
    console.print(f"[dim]Environment: {config.ENVIRONMENT}[/dim]\n")
    cli_main()
