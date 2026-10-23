import requests
from checks.base import BaseCheck

class CveCheck(BaseCheck):
    id = "PKG-002"
    name = "CVE critiques detectees"
    severity = "CRITICAL"
    score = 10

    def run(self, ssh_client):
        stdin, stdout, stderr = ssh_client.exec_command(
            'dpkg -l | grep "^ii" | awk \'{print $2, $3}\''
        )
        paquets = stdout.read().decode().strip().split('\n')
        cves_trouvees = []

        for paquet in paquets[:5]:
            try:
                url = "https://services.nvd.nist.gov/rest/json/cves/2.0"
                params = {
                    'keywordSearch': paquet,
                    'cvssV3Severity': 'CRITICAL'
                }
                response = requests.get(url, params=params, timeout=5)
                data = response.json()
                if data.get('totalResults', 0) > 0:
                    cves_trouvees.append(paquet)
            except:
                pass

        if cves_trouvees:
            return {
                'check': self.name,
                'severity': self.severity,
                'status': 'FAIL',
                'detail': f'CVE critiques trouvees : {cves_trouvees}'
            }
        return {
            'check': self.name,
            'severity': self.severity,
            'status': 'PASS',
            'detail': 'Aucune CVE critique detectee'
        }
