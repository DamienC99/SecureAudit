import paramiko
import getpass
from core.report import generer_rapport
from core.scanner import load_all_checks
RECOMMANDATIONS = {
    'SSH-001': 'Desactiver le root login : PermitRootLogin no dans /etc/ssh/sshd_config',
    'SSH-002': 'Desactiver auth par mot de passe : PasswordAuthentication no dans /etc/ssh/sshd_config',
    'FILE-001': 'Corriger les permissions : chmod 640 /etc/shadow',
    'FILE-002': 'Corriger les permissions : chmod 644 /etc/passwd',
    'FILE-003': 'Auditer les fichiers SUID : find / -perm -4000 -type f',
    'FILE-004': 'Corriger les repertoires world-writable : chmod o-w <repertoire>',
    'FILE-005': 'Auditer les crons : crontab -l && ls /etc/cron.*',
    'FIRE-001': 'Activer le firewall : ufw enable',
    'PKG-001': 'Mettre a jour le systeme : apt upgrade -y',
    'PKG-002': 'Appliquer les patches de securite CVE',
    'PKG-003': 'Mettre a jour le kernel : apt upgrade linux-image',
    'PORTS-001': 'Fermer les ports inutiles avec ufw',
    'USER-001': 'Supprimer les comptes avec uid=0 non autorises',
}
def get_note(score):
    if score >= 90:
        return "A — Excellent"
    elif score >= 75:
        return "B — Bon"
    elif score >= 50:
        return "C — Moyen"
    elif score >= 25:
        return "D — Mauvais"
    else:
        return "F — Critique"
def calculer_score(ip, username, password):
    # Connexion SSH
    ssh = paramiko.SSHClient()
    ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())
    ssh.connect(ip, username=username, password=password)

    checks = load_all_checks()
    resultats = []
    points_risque = 0

    for check in checks:
        resultat = check.run(ssh)
        if resultat:
            resultat['check_id'] = check.id
        if resultat and resultat.get('status') == 'FAIL':
            points_risque += check.score
            resultats.append(resultat)

    ssh.close()

    score = max(0, 100 - points_risque)

    return {
        'ip': ip,
        'score': score,
        'resultats': resultats,
        'total_checks': len(checks),
        'checks_fail': len(resultats),
        'note': get_note(score)
    }

if __name__ == "__main__":
    motdepasse = getpass.getpass("Mot de passe SSH : ")
    rapport = calculer_score(
        '192.168.56.103',
        'cible',
        motdepasse
    )
    print(f"\n{'='*40}")
    print(f"  SCORE DE SECURITE : {rapport['score']}/100")
    print(f"  NOTE : {rapport['note']}")
    print(f"{'='*40}")
    print(f"  Checks : {rapport['checks_fail']}/{rapport['total_checks']} echoues")
    print(f"\n  FAILLES DETECTEES :")
    for r in rapport['resultats']:
        print(f"  [{r['severity']}] {r['check']} : {r['detail']}")
        reco = RECOMMANDATIONS.get(r.get('check_id', ''), 'Voir la documentation')
        print(f"  → Recommandation : {reco}")
    generer_rapport(rapport)
