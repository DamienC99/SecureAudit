from checks.base import BaseCheck
class KernelCheck(BaseCheck):
    id = "PKG-003"
    name = "Kernel non mis a jour"
    severity = "CRITICAL"
    score = 9
    def run(self, ssh_client):
        stdin, stdout, stderr = ssh_client.exec_command(
            'apt list --upgradable 2>/dev/null | grep linux-image'
        )
        output = stdout.read().decode().strip()
        if output:
            return {
                'check': self.name,
                'severity': self.severity,
                'status': 'FAIL',
                'detail': 'Mise a jour du kernel disponible !'
            }
        return {
            'check': self.name,
            'severity': self.severity,
            'status': 'PASS',
            'detail': 'Kernel a jour'
        }
