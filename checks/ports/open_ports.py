from checks.base import BaseCheck
import nmap

class OpenPortsCheck(BaseCheck):
    id = "PORTS-001"
    name = "Ports ouverts inattendus"
    severity = "CRITICAL"
    score = 10
    autorise = [22]

    def run(self, ssh_client):
        ip = ssh_client.get_transport().getpeername()[0]
        print(f"[*] Scan des ports...")
        nm = nmap.PortScanner()
        nm.scan(ip, '1-1024')

        ports_ouverts = []
        for port in nm [ip]['tcp']:
            etat = nm[ip]['tcp'][port]['state']
            service = nm[ip]['tcp'][port]['name']
            if etat == 'open' and port not in self.autorise :
                ports_ouverts.append({
                    'port': port,
                    'service': service,
                    'etat': service
                })
                print(f"[+] Port {port} ouvert - {service}")

        if ports_ouverts:
            return {
                'check': self.name,
                'severity': self.severity,
                'status': 'FAIL',
                'detail': f'{len(ports_ouverts)} ports ouverts detectes : {[p["port"] for p in ports_ouverts]}'
            }
        return {
            'check': self.name,
            'severity': self.severity,
            'status': 'PASS',
            'detail': 'Aucun port suspect detecte'
        }
