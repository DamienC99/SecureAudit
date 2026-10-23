from checks.base import BaseCheck
class WorldWritableCheck(BaseCheck):
    id = "FILE-004"
    name = "Repertoires world-writable"
    severity = "MEDIUM"
    score = 6
    def run(self, ssh_client):
        stdin, stdout, stderr = ssh_client.exec_command(
            'find / -type d -perm -o+w 2>/dev/null'
        )
        output = stdout.read().decode()
        fichiers = [l for l in output.strip().split('\n') if l]
        if len(fichiers) > 5:
            return {
                'check': self.name,
                'severity': self.severity,
                'status': 'FAIL',
                'detail': 'Repertoires world-writable detectes !'
            }
        return {
            'check': self.name,
            'severity': self.severity,
            'status': 'PASS',
            'detail': 'Aucun repertoire world-writable suspect'
        }
