#Script_Kiddie

import os
import datetime
import requests
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.prompt import Prompt
from rich import box

console = Console()

def clear_screen():
    os.system("cls" if os.name == "nt" else "clear")

def bannerP68():
    clear_screen()
    console.print(
        Panel(
            "[bold yellow]🚀 Payload Generator + SSH Config + Host Checker[/bold yellow]\n"
            "[white]Buat payload HTTP Injector dengan validasi host dan template SSH config otomatis.[/white]",
            title="[bold red]🔥 Ninja Toolkit - P68[/bold red]",
            box=box.DOUBLE,
            padding=(1, 2),
            border_style="bright_magenta",
        )
    )

def test_host_reachable(host):
    try:
        url = f"http://{host}" if not host.startswith("http") else host
        response = requests.head(url, timeout=3)
        return response.status_code < 400
    except:
        return False

def generate_ssh_config(host, port=22, user="user", password="password"):
    return f"""
# SSH Config Generator (Auto)

Host: {host}
Port: {port}
Username: {user}
Password: {password}

Use with HTTP Injector / OpenVPN Custom Config
"""

def create_payload():
    bannerP68()

    # ✅ Input Host
    while True:
        host = Prompt.ask("🌐 Masukkan [cyan]Host/Bug[/cyan] (cth: www.example.com)")
        if test_host_reachable(host):
            console.print("[green]✅ Host aktif dan responsif[/green]")
            break
        else:
            retry = Prompt.ask("[red]❌ Host tidak responsif[/red]. Coba lagi? (y/n)", choices=["y", "n"], default="y")
            if retry == "n":
                return

    # ✅ Input Payload
    path = Prompt.ask("🛣️ Path (cth: / atau /index.html)", default="/")
    method = Prompt.ask("🔧 HTTP Method", choices=["GET", "POST", "CONNECT"], default="GET")
    inject_type = Prompt.ask("💉 Jenis Payload", choices=["Normal", "Split", "Reverse"], default="Normal")
    x_forward = Prompt.ask("📡 Tambahkan X-Forwarded-For? (y/n)", choices=["y", "n"], default="y")
    keep_alive = Prompt.ask("🔁 Tambahkan keep-alive? (y/n)", choices=["y", "n"], default="y")

    # ✅ Payload Building
    payload_lines = []

    if inject_type == "Normal":
        payload_lines.append(f"{method} {path} HTTP/1.1")
    elif inject_type == "Split":
        payload_lines.append(f"{method} [host] HTTP/1.1")
        payload_lines.append(f"Host: {host}")
    elif inject_type == "Reverse":
        payload_lines.append(f"{method} {host} HTTP/1.1")

    if inject_type != "Split":
        payload_lines.append(f"Host: {host}")
    if x_forward == "y":
        payload_lines.append(f"X-Forwarded-For: {host}")
    if keep_alive == "y":
        payload_lines.append("Connection: keep-alive")
    payload_lines.append("User-Agent: Mozilla/5.0")
    payload_lines.append("\r\n")

    final_payload = "\n".join(payload_lines)

    # ✅ Tampilkan hasil
    console.print(
        Panel(
            f"[bold green]Payload berhasil dibuat![/bold green]\n\n[white]{final_payload}[/white]",
            title="🎯 Payload HTTP Injector",
            border_style="bright_green",
        )
    )

    # ✅ Auto SSH Config
    ssh_choice = Prompt.ask("🔐 Buat config SSH juga? (y/n)", choices=["y", "n"], default="n")
    ssh_config_text = ""
    if ssh_choice == "y":
        port = Prompt.ask("📌 Port SSH", default="22")
        user = Prompt.ask("👤 Username", default="user")
        password = Prompt.ask("🔑 Password", default="password")
        ssh_config_text = generate_ssh_config(host, port, user, password)

        console.print(
            Panel(
                f"[bold yellow]SSH Config:[/bold yellow]\n[white]{ssh_config_text}[/white]",
                title="🔐 SSH Configuration",
                border_style="cyan"
            )
        )

    # ✅ Simpan ke file
    save = Prompt.ask("💾 Simpan semua ke file? (y/n)", choices=["y", "n"], default="y")
    if save == "y":
        filename = f"payload_{host.replace('.', '_')}_{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
        try:
            with open(filename, "w") as f:
                f.write(final_payload)
                if ssh_config_text:
                    f.write("\n\n" + ssh_config_text)
            console.print(f"[green]✅ File disimpan: [bold]{filename}[/bold][/green]")
        except Exception as e:
            console.print(f"[red]❌ Gagal menyimpan file: {e}[/red]")

    # ✅ Salin ke clipboard
    copy = Prompt.ask("📋 Salin payload ke clipboard? (y/n)", choices=["y", "n"], default="n")
    if copy == "y":
        try:
            import pyperclip
            pyperclip.copy(final_payload)
            console.print("[green]📋 Payload disalin ke clipboard[/green]")
        except ImportError:
            console.print("[red]❌ pyperclip tidak ditemukan. Install via: pip install pyperclip[/red]")

    console.input("\n[bold cyan]Tekan Enter untuk kembali ke submenu...[/bold cyan]")

def p68_payload_generator_menu():
    create_payload()
