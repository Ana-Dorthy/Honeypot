# HONEYPY Setup Complete! 🎉

## Project Status: ✅ FULLY DEPLOYED AND RUNNING

The SSH honeypot project has been successfully initialized, configured, and deployed. All components are currently running.

## What's Running

### 1. SSH Honeypot
- **Status**: ✅ Running
- **Port**: 2222
- **Process ID**: 18161
- **Command**: `python honeypy.py -a 0.0.0.0 -p 2222 --ssh`
- **Access**: SSH to `localhost:2222` or `your-ip:2222`

### 2. HTTP Honeypot (WordPress Login)
- **Status**: ✅ Running  
- **Port**: 8080
- **Process ID**: 18245
- **Command**: `python honeypy.py -a 0.0.0.0 -p 8080 --http`
- **Access**: http://localhost:8080 or http://your-ip:8080
- **Default Credentials**: admin/deeboodah

### 3. Dashboard
- **Status**: ✅ Running
- **Port**: 8050
- **Process ID**: 18279
- **Access**: http://localhost:8050 or http://your-ip:8050
- **Features**: Real-time statistics, charts, and data tables

## Project Structure

```
/Users/anagoldina/Downloads/ssh_honeypy-main/
├── honeypy_env/              # Python virtual environment
├── static/
│   └── server.key           # SSH server key (generated)
├── log_files/
│   ├── creds_audits.log     # SSH credentials log
│   ├── cmd_audits.log       # SSH commands log
│   └── http_audit.log       # HTTP login attempts log
├── templates/               # HTML templates
├── assets/                  # Images and static files
├── start_honeypot.sh        # SSH honeypot startup script
├── start_dashboard.sh       # Dashboard startup script
└── systemd/honeypy.service  # Systemd service file (Linux)
```

## Quick Commands

### Start SSH Honeypot
```bash
cd /Users/anagoldina/Downloads/ssh_honeypy-main
./start_honeypot.sh
```

### Start Dashboard
```bash
cd /Users/anagoldina/Downloads/ssh_honeypy-main
./start_dashboard.sh
```

### Manual Start (with virtual environment)
```bash
cd /Users/anagoldina/Downloads/ssh_honeypy-main
source honeypy_env/bin/activate

# SSH Honeypot
python honeypy.py -a 0.0.0.0 -p 2222 --ssh

# HTTP Honeypot  
python honeypy.py -a 0.0.0.0 -p 8080 --http

# Dashboard
python web_app.py
```

## Testing the Honeypots

### Test SSH Honeypot
```bash
ssh -p 2222 testuser@localhost
# Try any username/password combination
# Commands like 'ls', 'pwd', 'whoami' will be logged
```

### Test HTTP Honeypot
```bash
curl -X POST http://localhost:8080/wp-admin-login \
  -d "username=admin&password=deeboodah"
```

## Monitoring

### View Logs
```bash
# SSH credentials
tail -f log_files/creds_audits.log

# SSH commands
tail -f log_files/cmd_audits.log

# HTTP attempts
tail -f log_files/http_audit.log
```

### Check Running Processes
```bash
ps aux | grep honeypy
lsof -i :2222  # SSH honeypot
lsof -i :8080  # HTTP honeypot
lsof -i :8050  # Dashboard
```

## Configuration

### Environment Variables
- `COUNTRY=True` in `public.env` enables IP geolocation (may be rate limited)

### SSH Honeypot Options
- `-a 0.0.0.0`: Listen on all interfaces
- `-p 2222`: Port number
- `--ssh`: SSH honeypot mode
- `-u username -w password`: Set specific credentials
- `--tarpit`: Enable tarpit mode (slow down attackers)

### HTTP Honeypot Options
- `-a 0.0.0.0`: Listen on all interfaces  
- `-p 8080`: Port number
- `--http`: HTTP honeypot mode
- `-u username -w password`: Set specific credentials

## Security Notes

⚠️ **Important Security Considerations:**

1. **Port 22**: If you want to use the standard SSH port (22), you'll need root privileges and should stop the system SSH service first
2. **Firewall**: Ensure your firewall allows the ports you're using (2222, 8080, 8050)
3. **Network Access**: The honeypots are currently listening on all interfaces (0.0.0.0)
4. **Logs**: Monitor the log files for suspicious activity
5. **Isolation**: Consider running this on a separate VPS or isolated network

## Troubleshooting

### If honeypots won't start:
1. Check if ports are already in use: `lsof -i :PORT`
2. Ensure virtual environment is activated: `source honeypy_env/bin/activate`
3. Check Python dependencies: `pip list`

### If dashboard shows no data:
1. Ensure log files exist and have proper permissions
2. Check if honeypots are actually receiving connections
3. Verify log file paths in the code

## Next Steps

1. **Production Deployment**: For production use, consider:
   - Using a VPS with public IP
   - Setting up proper firewall rules
   - Using systemd for service management (Linux)
   - Setting up log rotation
   - Configuring monitoring alerts

2. **Customization**: 
   - Modify the emulated shell responses in `ssh_honeypot.py`
   - Customize the WordPress login page in `templates/`
   - Add more honeypot types (Telnet, SMTP, etc.)

3. **Security Hardening**:
   - Run as non-root user where possible
   - Implement proper log sanitization
   - Set up intrusion detection integration

## Support

The project is now fully operational! All components are running and ready to capture and log attack attempts.

For issues or questions, refer to the original README.md or the project's GitHub repository.


