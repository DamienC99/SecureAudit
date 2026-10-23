import nmap
import sys
def scanner_ports(ip_cible):
    print(f"[*] Scan des ports de {ip_cible}...")
    scanner = nmap.PortScanner()
    scanner.scan(ip_cible, '1-1024')
    ports_ouverts = []
    for port in scanner[ip_cible]['tcp']:
        etat = scanner[ip_cible]['tcp'][port]['state']
        service = scanner[ip_cible]['tcp'][port]['name']
        if etat =='open':
            ports_ouverts.append({
               'port': port,
               'service': service,
               'etat': etat
            })
            print(f"  [+] Port {port} ouvert - service : {service}")
    return ports_ouverts
if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: sudo python ports.py <IP_CBLE>")
        sys.exit(1)
    ip = sys.argv[1]
    resultats = scanner_ports(ip)
    print(f"\n[*] {len(resultats)} ports ouverts trouvés")

