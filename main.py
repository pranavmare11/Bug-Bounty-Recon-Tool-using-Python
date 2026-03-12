import subprocess

def sub_domain_enumeration():
    website = input("Enter a WebSite Name: ")
    subprocess.run(["subfinder", "-d", website, "-o", "subdomain.txt"])
sub_domain_enumeration()

def dns_enumetation():
    website = input("Enter a WebSite Name: ")
    subprocess.run(["dnsx", "-d", website, "-w", "wordlist.txt", "-o", "dns.txt"])
dns_enumetation()

def resolve_subdomain():
    subprocess.run(["dnsx", "-l", "subdomain.txt", "-o", "resolve.txt"])
resolve_subdomain()

def httpx():
    subprocess.run(["httpx", "-l", "resolve.txt", "-mc 200,403", "-silent", "-o", "alive_200.txt"])
httpx()

def port_scan():
    subprocess.run(["nmap","-iL","alive_200.txt","-oN","ports.txt"])
port_scan()

def Buruteforce():
    website = input("Enter a WebSite Name: ")
    subprocess.run(["ffuf", "-u", f"https://{website}/FUZZ", "-w", "common.txt"])
Buruteforce()