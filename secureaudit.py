import argparse                          # le parser des arguments (--target, --user...)
import getpass                           # optionnel : demander le mot de passe sans l'afficher
import sys                               # sys.exit(1) pour quitter en cas d'erreur
import paramiko                          # seulement pour attraper ses exceptions (AuthenticationException)

from rich.console import Console         # affichage coloré, spinner avec console.status()
from rich.table import Table             # le tableau des résultats

from core.scoring import calculer_score  # d'après vos signatures
from core.report import generer_rapport

console = Console()

COULEURS = {
    "CRITICAL": "red",
    "HIGH": "dark_orange",
    "MEDIUM": "yellow",
}

def main():
    parser = argparse.ArgumentParser(description="SecureAudit - audit de sécurité d'un serveur Linux")
    parser.add_argument("--target", required=True, help="IP du serveur à auditer")
    parser.add_argument("--user", required=True, help="Nom d'utilisateur SSH")
    parser.add_argument("--password", help="Mot de passe SSH")
    parser.add_argument("--output", default="rapport_audit.pdf", help="Nom du fichier PDF généré")
    args = parser.parse_args()
    if args.password is None:
        args.password = getpass.getpass("Mot de passe SSH : ")
    console.print(f"[bold cyan]SecureAudit[/] - audit de {args.target}")
    try:
        with console.status("Audit de sécurité en cours..."):
            resultat = calculer_score( args.target, args.user, args.password)
    except paramiko.ssh_exception.NoValidConnectionsError:
        console.print("[red]Connection au serveur impossible[/]")
        sys.exit(1)
    except paramiko.AuthenticationException:
        console.print("[red]Mot de passe SSH erroné[/]")
        sys.exit(1)
    table = Table(title="tableau des échecs")
    table.add_column("Sévérité")
    table.add_column("Identifiant du check")
    table.add_column("Détail")
    for test in resultat['resultats']:
        if test["severity"] == "CRITICAL":
            couleur = "red"
        elif test["severity"] == "HIGH":
            couleur = "dark_orange"
        elif test["severity"] == "MEDIUM":
            couleur = "yellow"
        else:
            couleur = "white"
        table.add_row(f'[{couleur}]{test["severity"]}[/]', test["check_id"], test["detail"])
    console.print(table)
    console.print(f"Score : [bold]{resultat['score']}/100[/] - Note {resultat['note']} ({resultat['checks_fail']}/{resultat['total_checks']} checks échoués)")
    generer_rapport( resultat, args.output)
    console.print(f"[green]{args.output} s'est généré avec succès[/]")
if __name__ == "__main__":
    main()
