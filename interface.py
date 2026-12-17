import os

from time import sleep
from InquirerPy import inquirer
from rich.console import Console
from rich.panel import Panel
from rich.columns import Columns
from rich.align import Align


console = Console()


def clear_console():
    # 'nt' correspond à Windows, 'posix' correspond à Linux et macOS
    os.system('cls' if os.name == 'nt' else 'clear')


def creer_titre_tour(player):
    Title = f"Tour de {player.name} - Vague {player.actual_wave}"
    en_tete = Panel(
        Align.center(Title, style=f"bold blue"),
        border_style="blue"
    )
    return en_tete


def creer_text_equipe(equipe):
    return "\n".join([f"{membre['name']} - HP: {membre['HP']}" for membre in equipe])


def creer_team_panel(equipe):
    text_equipe = creer_text_equipe(equipe)
    col_team = Panel(text_equipe, title="🟢 Equipe",
                     border_style="green", expand=True)
    return col_team


def creer_text_monstre(monstre):
    return f"{monstre['name']} - HP: {monstre['HP']}"


def creer_monstre_panel(monstre):
    text_monstre = creer_text_monstre(monstre)
    col_monstre = Panel(text_monstre, title="🔴 Monstre",
                        border_style="red", expand=True)
    return col_monstre


def creer_infos_panel(evenement):
    message = evenement["message"]
    panel = Panel(message, title="Infos", border_style="yellow", expand=True)
    return panel


def afficher_evenements(player, evenements):
    titre_tour = creer_titre_tour(player)
    for evenement in evenements:
        clear_console()

        team = creer_team_panel(evenement["team"])
        monster = creer_monstre_panel(evenement["monster"])
        infos = creer_infos_panel(evenement)
        console.print(titre_tour)
        console.print(Columns([team, infos, monster]))

        sleep(0.5)
        
        
def afficher_scores(scores):
    for score in scores:
        print(f"{score['player_name']} : {score['waves']}")
    sleep(5)




def get_valid_choice(message, options, error_message):
    clear_console()
    choice = inquirer.select(
        message=message,
        choices=options,
        max_height=10,
    ).execute()
    return options.index(choice) + 1