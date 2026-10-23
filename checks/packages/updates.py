from checks.base import BaseCheck
class MissingUpdatesCheck(BaseCheck):
    id = "PKG-001"
    name = "Mises a jour manquantes"
    severity = "HIGH"
    score = 8
    def run(self, ssh_client):
        stdin, stdout, stderr = ssh_client.exec_command(
            'apt list --upgradable 2>/dev/null'
        )
        output = stdout.read().decode()
        lignes = [l for l in output.strip().split('\n') if l and not l.startswith('Listing')]
        if len(lignes) > 0:
            return {
                'check': self.name,
                'severity': self.severity,
                'status': 'FAIL',
                'detail': 'Mises a jour de securite manquantes !'
            }
        return {
            'check': self.name,
            'severity': self.severity,
            'status': 'PASS',
            'detail': 'Systeme a jour'
        }
