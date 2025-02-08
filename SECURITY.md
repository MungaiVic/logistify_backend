# Security Policy

## Reporting Vulnerabilities
**We take security seriously.** If you discover a security vulnerability, please help us by responsibly disclosing it.  
- **How to Report**:  

[//]: # (  - Open a [GitHub Security Advisory]&#40;https://github.com/your-repo/security/advisories&#41; &#40;preferred&#41;.  )
  - Email `victornmungai@gmail.com` with "[SECURITY]" in the subject.  
- **Response Time**: We aim to acknowledge reports within **48 hours** and provide a fix timeline.  
- **Scope**: Include steps to reproduce, affected versions, and potential impact.  

---

## Security Practices
### Secure Development  
- **Static Analysis**: Code is scanned with [Bandit](https://bandit.readthedocs.io/) for Python vulnerabilities (SAST).  
- **Dependency Scanning**: [safety](https://pyup.io/safety/) checks for vulnerable packages in `requirements.txt`.  
- **Pre-Commit Hooks**: Automated checks for secrets, code quality, and security issues before commits.  

### Secrets Management  
- **No Hardcoded Secrets**: Secrets (e.g., API keys, DB credentials) are stored in `.env` files using [`django-environ`](https://django-environ.readthedocs.io/).  
- **Git Exclusion**: `.env` files are excluded from version control (see [.gitignore](.gitignore)).  

### Infrastructure & Deployment  
- **HTTPS**: Local development uses TLS via `mkcert`. Production deployments enforce HTTPS with HSTS.  
- **Security Headers**: Enabled via `django-csp` (Content Security Policy) and Django’s security middleware.  

---

## Incident Response Plan
1. **Triage**: Validate and prioritize the vulnerability.  
2. **Containment**: Mitigate risk (e.g., revoke exposed secrets, patch systems).  
3. **Fix**: Develop and test a patch in a private branch.  
4. **Disclosure**: Notify affected parties and release fixes (following [CVE](https://cve.mitre.org/) guidelines).  

---

## Compliance
- **GDPR**: User data is encrypted at rest and in transit.  
- **OWASP Top 10**: Mitigations in place (e.g., CSRF protection, XSS filtering).  

---

## Security Tools  
- **Automated Scans**:  
  - `pre-commit` hooks for Bandit, `safety`, and `detect-secrets`.  
  - GitHub Actions for CI/CD security checks.  
- **Monitoring**: [django-axes](https://django-axes.readthedocs.io/) for brute-force attack detection.  

---

## Acknowledgments  
We thank security researchers and contributors who help improve this project’s security.  