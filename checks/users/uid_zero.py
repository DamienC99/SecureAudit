from checks.base import BaseCheck

class UidZeroCheck(BaseCheck):
    id = "USER-001"
    name = "Compte avec uid zero"
    severity = "CRITICAL"
    score = 9

    def run(self, ssh_client):
        stdin, stdout, stderr = ssh_client.exec_command(
            "awk -F: '$3==0' /etc/passwd"
        )
        output = stdout.read().decode()
        lines = output.strip().split('\n')
        comptes = [l for l in lines if l and not l.startswith('root')]
        if comptes:
            return {
                'check': self.name,
                'severity': self.severity,
                'status': 'FAIL',
                'detail': 'Compte non-root avec uid=0 detecte !'
            }
        return {
            'check': self.name,
            'severity': self.severity,
            'status': 'PASS',
            'detail': 'Aucun compte suspect avec uid=0'


        }
