from checks.base import BaseCheck
class ShadowPermsCheck(BaseCheck):
    id = "FILE-001"
    name = "Permission etc shadow"
    severity = "CRITICAL"
    score = 10
    def run(self, ssh_client):
        stdin, stdout, stderr = ssh_client.exec_command(
            'stat -c "%a" /etc/shadow'
        )
        output = stdout.read().decode()
        perms = output.strip()
        if perms not in ['640', '000']:
            return {
                'check': self.name,
                'severity': self.severity,
                'status': 'FAIL',
                'detail': 'Permissions /etc/shadow trop ouvertes !'
            }
        return {
            'check': self.name,
            'severity': self.severity,
            'status': 'PASS',
            'detail': 'Permissions /etc/shadow correctes'
        }
