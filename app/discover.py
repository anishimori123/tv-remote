"""Finds LG TVs on your home Wi-Fi by themselves, so you don't need to type the TV address.

It sends a small "is there an LG TV here?" message to your home network (called SSDP),
and LG TVs that are on answer with their address.
"""
import re
import socket
import time

SEARCHES = ["urn:lge-com:service:webos-second-screen:1", "urn:dial-multiscreen-org:service:dial:1"]


def find_tvs(wait=3.0):
    found = {}
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM, socket.IPPROTO_UDP)
    sock.setsockopt(socket.IPPROTO_IP, socket.IP_MULTICAST_TTL, 2)
    sock.settimeout(0.5)
    try:
        for _ in range(2):
            for st in SEARCHES:
                msg = ("M-SEARCH * HTTP/1.1\r\nHOST: 239.255.255.250:1900\r\n"
                       f"MAN: \"ssdp:discover\"\r\nMX: 2\r\nST: {st}\r\n\r\n")
                sock.sendto(msg.encode(), ("239.255.255.250", 1900))
        end = time.time() + wait
        while time.time() < end:
            try:
                data, (ip, _) = sock.recvfrom(4096)
            except socket.timeout:
                continue
            text = data.decode(errors="ignore")
            is_lg = "lge-com" in text or re.search(r"webos", text, re.I)
            if is_lg:
                found[ip] = True
    finally:
        sock.close()
    return sorted(found)


if __name__ == "__main__":
    print(find_tvs() or "No LG TV found. Is it on, and on the same Wi-Fi?")
