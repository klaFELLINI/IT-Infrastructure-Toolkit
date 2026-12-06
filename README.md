# IT Infrastructure Toolkit

Small, read-only diagnostic scripts for system administrators and DevOps engineers. The scripts run without elevated privileges.

| Script | What it checks | Requirements |
| --- | --- | --- |
| `system-report.sh` | OS and architecture, uptime and load, memory, and mounted filesystem usage | Linux or macOS with Bash and standard OS utilities |
| `http-check.py` | HTTP status and time to receive response headers from one endpoint | Python 3.8+ with the standard library |

## Usage

Run the commands from the repository directory.

```bash
bash system-report.sh
python3 http-check.py https://example.com/ --expect 200 --timeout 5
```

The system report keeps collecting other sections if a command fails. Its output can include mount paths and system details, so review it before sharing.

The HTTP check makes a single GET request, checks the status without following redirects, and stops reading after the response headers. HTTPS uses Python's default certificate and hostname verification. The timeout applies to socket operations and is not an overall wall-clock deadline.

Both scripts return exit code `0` on success, `1` on a diagnostic failure, and `2` for invalid command-line arguments. Run either script with `--help` to see its arguments.

## License

[MIT](LICENSE)
