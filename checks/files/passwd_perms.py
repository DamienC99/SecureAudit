from checks.base import BaseCheck
class PasswdPermsCheck(BaseCheck):
    id = "FILE-002"
    name = "Permission etc passwd"
    severity = "CRITICAL"
    score = 9
    def run(self, ssh_client):
        stdin, stdout, stderr = ssh_client.exec_command(
            'stat -c "%a" /etc/passwd'
        )
        output = stdout.read().decode()
        perms = output.strip()
        if perms not in ['644']:
            return {
                'check': self.name,
                'severity': self.severity,
                'status': 'FAIL',
                'detail': 'Permissions /etc/passwd trop ouvertes !'
            }
        return {
            'check': self.name,
            'severity': self.severity,
            'status': 'PASS',
            'detail': 'Permissions /etc/passwd correctes'
        }
