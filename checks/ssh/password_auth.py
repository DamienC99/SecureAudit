from checks.base import BaseCheck

class PasswordAuthChecks(BaseCheck):
    id = "SSH-002"
    name = "Password auth active"
    severity = "HIGH"
    score = 8

    def run(self, ssh_client):
        stdin, stdout, stderr = ssh_client.exec_command(
            'grep PasswordAuthentication /etc/ssh/sshd_config'
        )
        output = stdout.read().decode()
        if 'yes' in output.lower():
            return {
                'check': self.name,
                'severity': self.severity,
                'status': 'FAIL',
                'detail': 'Authentification par mot de passe active !'
            }
        return {
            'check': self.name,
            'severity': self.severity,
            'status': 'PASS',
            'detail': 'Authentification par mot de passe desactivee'
        }
