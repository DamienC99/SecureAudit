from checks.base import BaseCheck
class CronCheck(BaseCheck):
    id = "FILE-005"
    name = "Crons suspects"
    severity = "MEDIUM"
    score = 6
    def run(self, ssh_client):
        stdin, stdout, stderr = ssh_client.exec_command(
            'ls /etc/cron.d/ /etc/cron.daily/ /etc/cron.weekly/ 2>/dev/null'
        )
        output = stdout.read().decode()
        fichiers = [l for l in output.strip().split('\n') if l]
        if len(fichiers) > 10:
            return {
                'check': self.name,
                'severity': self.severity,
                'status': 'FAIL',
                'detail': 'Nombre de crons suspects eleve !'
            }
        return {
            'check': self.name,
            'severity': self.severity,
            'status': 'PASS',
            'detail': 'Nombre de crons acceptable'
        }
