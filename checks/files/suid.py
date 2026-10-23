from checks.base import BaseCheck
class SuidCheck(BaseCheck):
    id = "FILE-003"
    name = "Fichier SUID suspects"
    severity = "HIGH"
    score = 8
    def run(self, ssh_client):
        stdin, stdout, stderr = ssh_client.exec_command(
            'find / -perm -4000 -type f 2>/dev/null'
        )
        output = stdout.read().decode()
        fichiers = [l for l in output.strip().split('\n') if l]
        if len(fichiers) > 10:
            return {
                'check': self.name,
                'severity': self.severity,
                'status': 'FAIL',
                'detail': 'Trop de fichiers SUID detectes !'
            }
        return {
            'check': self.name,
            'severity': self.severity,
            'status': 'PASS',
            'detail': 'Nombre de fichiers SUID acceptable'
        }
