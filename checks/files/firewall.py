from checks.base import BaseCheck
class FirewallCheck(BaseCheck):
    id = "FIRE-001"
    name = "Firewall desactive"
    severity = "CRITICAL"
    score = 9
    def run(self, ssh_client):
        stdin, stdout, stderr = ssh_client.exec_command(
            'ufw status'
        )
        output = stdout.read().decode()
        if 'inactive' in output.lower():
            return {
                'check': self.name,
                'severity': self.severity,
                'status': 'FAIL',
                'detail': 'Firewall UFW est desactive !'
            }
        return {
            'check': self.name,
            'severity': self.severity,
            'status': 'PASS',
            'detail': 'Firewall UFW est actif !'
        }
