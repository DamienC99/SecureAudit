from checks.base import BaseCheck

class RootLoginCheck(BaseCheck):
    id = "SSH-001"
    name = "Root login SSH autorise"
    severity = "CRITICAL"
    score = 10

    def run(self, ssh_client):
        stdin, stdout, stderr = ssh_client.exec_command(
            'grep PermitRootLogin /etc/ssh/sshd_config'
        )
        output = stdout.read().decode()
        if 'yes' in output.lower():
            return {
                'check': self.name,
                'severity': self.severity,
                'status': 'FAIL',
                'detail': 'Root login SSH est autorise !'
            }
        return {
            'check': self.name,
            'severity': self.severity,
            'status': 'PASS',
            'detail': 'Root login SSH est desactive'
        }
