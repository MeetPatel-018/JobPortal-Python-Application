# Security Notice

## Environment Variables

This project uses environment variables for sensitive configuration:

1. Copy `.env.example` to `.env`
2. Update `.env` with your actual credentials
3. **Never commit `.env` to version control**

## Database Security

- Change default MySQL passwords in production
- Use strong, unique passwords
- Consider using MySQL's SSL connections
- Limit database user permissions

## Recommendations

- Use a virtual environment
- Keep dependencies updated
- Review code for potential vulnerabilities
- Use HTTPS in production deployments
