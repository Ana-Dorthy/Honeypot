#!/usr/bin/env python3

import paramiko
import time
import threading

def test_ssh_connection(username, password, port=2222):
    """Test SSH connection to honeypot"""
    try:
        # Create SSH client
        client = paramiko.SSHClient()
        client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
        
        # Connect to honeypot
        print(f"Testing connection with username: {username}, password: {password}")
        client.connect('127.0.0.1', port=port, username=username, password=password, timeout=10)
        
        # Create interactive shell
        shell = client.invoke_shell()
        time.sleep(1)
        
        # Send some commands
        commands = ['pwd', 'whoami', 'ls', 'cat jumpbox1.conf', 'exit']
        
        for cmd in commands:
            print(f"Sending command: {cmd}")
            shell.send(cmd + '\n')
            time.sleep(1)
            
            # Read response
            if shell.recv_ready():
                response = shell.recv(1024).decode('utf-8')
                print(f"Response: {response}")
        
        client.close()
        print(f"Connection test completed for {username}/{password}\n")
        
    except Exception as e:
        print(f"Connection failed for {username}/{password}: {e}\n")

def main():
    # Test different credential combinations
    test_credentials = [
        ('admin', 'admin'),
        ('root', 'password'),
        ('user', '123456'),
        ('test', 'test'),
        ('admin', 'deeboodah'),
        ('guest', 'guest')
    ]
    
    print("🧪 Testing SSH Honeypot with multiple credentials...")
    print("=" * 50)
    
    for username, password in test_credentials:
        test_ssh_connection(username, password)
        time.sleep(2)  # Wait between tests
    
    print("✅ SSH honeypot testing completed!")
    print("Check the log files for captured data.")

if __name__ == "__main__":
    main()

