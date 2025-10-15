# 🔐 SSH Honeypot Testing Guide

## How to Connect to the SSH Honeypot

The SSH honeypot is running on **port 2222** and accepts **ANY** username and password combination.

### Method 1: Using Terminal (macOS/Linux)

```bash
# Connect to the SSH honeypot
ssh -p 2222 anyusername@127.0.0.1

# When prompted for password, enter anything (it will accept any password)
# Example:
# Username: admin
# Password: password123
```

### Method 2: Using SSH Client (Windows)

1. Open PuTTY or any SSH client
2. Host: `127.0.0.1`
3. Port: `2222`
4. Username: `any username` (e.g., admin, root, user, test)
5. Password: `any password` (e.g., password, 123456, admin)

### Method 3: Using Command Line with Specific Credentials

```bash
# Test with specific credentials
ssh -p 2222 admin@127.0.0.1
# Enter password: admin

# Or test with root credentials
ssh -p 2222 root@127.0.0.1
# Enter password: password
```

## What Happens When You Connect

1. **Connection Accepted**: The honeypot accepts any username/password
2. **Welcome Banner**: You'll see "Welcome to Ubuntu 22.04 LTS (Jammy Jellyfish)!"
3. **Fake Shell**: You get a fake shell prompt: `corporate-jumpbox2$`
4. **Commands Logged**: Any commands you type are logged

## Test Commands to Try

Once connected, try these commands to see them logged:

```bash
pwd          # Shows fake path
whoami       # Shows fake user
ls           # Shows fake files
cat jumpbox1.conf  # Shows fake message
exit         # Disconnects
```

## Viewing Captured Data

### Check Log Files:
```bash
# SSH credentials
cat log_files/creds_audits.log

# SSH commands
cat log_files/cmd_audits.log

# HTTP attempts
cat log_files/http_audit.log
```

### View Dashboard:
- Open browser: http://127.0.0.1:8050
- You'll see charts and tables with captured data

## Example Session

```bash
$ ssh -p 2222 admin@127.0.0.1
admin@127.0.0.1's password: [enter any password]
Welcome to Ubuntu 22.0.4 LTS (Jammy Jellyfish)!

corporate-jumpbox2$ pwd
/usr/local

corporate-jumpbox2$ whoami
corpuser1

corporate-jumpbox2$ ls
jumpbox1.conf

corporate-jumpbox2$ cat jumpbox1.conf
Go to deeboodah.com

corporate-jumpbox2$ exit
Goodbye!
Connection to 127.0.0.1 closed.
```

## Important Notes

- ✅ **Any username/password works** - this is intentional for a honeypot
- ✅ **All attempts are logged** - both successful and failed logins
- ✅ **Commands are captured** - everything you type is recorded
- ✅ **Safe to test** - this is running locally on your machine

## Troubleshooting

If you can't connect:
1. Check if honeypot is running: `lsof -i :2222`
2. Restart honeypot: `./start_honeypot.sh`
3. Check logs: `tail -f honeypot.log`

## Security Note

This honeypot is designed to capture attack attempts. In a real deployment, you would:
- Run this on a separate VPS
- Use proper firewall rules
- Monitor for real attacks
- Never use real credentials

