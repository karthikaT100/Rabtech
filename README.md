# Cybersecurity Internship Task

## Legal Scope, Asset Inventory & Threat Modeling

**Prepared by:** Karthika T\
**Organization:** RabTech Academy\
**Task type:** Cybersecurity documentation and preliminary lab
connectivity checks\
**Date:** 07 December 2026

------------------------------------------------------------------------

## 1. Project Overview

This repository contains my cybersecurity internship task covering
authorized testing scope, asset inventory, a basic data-flow model,
threat identification, and preliminary connectivity checks.

The purpose of this exercise is to understand how to define a testing
boundary, identify in-scope assets, consider potential threats, and
record observations clearly.

> **Testing status:** The checks listed below are preliminary
> environment and connectivity checks only. A full vulnerability
> assessment or penetration test has not been performed.

## 2. Scope and Authorization

Testing must be limited to systems explicitly authorized for the
internship exercise. No public websites, third-party systems, or devices
outside the approved lab scope are included.

Before performing any further security testing, the scope, permitted
techniques, testing window, and evidence-handling requirements should be
confirmed with the internship provider.

## 3. Asset Inventory

  -----------------------------------------------------------------------
  Asset                   Description             Status
  ----------------------- ----------------------- -----------------------
  LAB-01                  Local training web      Not reachable during
                          application             checks; no service was
                          (`127.0.0.1:8080`)      listening on port 8080

  LAB-02                  Deliberately vulnerable Unreachable during
                          lab VM                  checks
                          (`192.168.56.20`)       

  LAB-03                  Ubuntu virtual machine  VM created, powered
                          in VirtualBox           off; Ubuntu OS/ISO not
                                                  installed
  -----------------------------------------------------------------------

**Host environment:** Windows 10 Pro with Oracle VirtualBox. The Ubuntu
virtual machine was created with 4 GB RAM, 2 CPU cores, and a 25 GB
virtual disk.

## 4. Data Flow Diagram

The application flow considered for the threat-model exercise is:

``` text
User  →  Browser  →  Web Application  →  Database
User  ←  Browser  ←  Web Application  ←  Database
```

The user sends a request through the browser to the web application. The
application may retrieve or update information in the database and
return a response to the user.

## 5. Threat Modeling -- STRIDE

  -----------------------------------------------------------------------
  STRIDE category         Example threat          Possible mitigation
  ----------------------- ----------------------- -----------------------
  Spoofing                An attacker             Strong authentication
                          impersonates a          and multi-factor
                          legitimate user         authentication

  Tampering               Data or requests are    Input validation,
                          modified without        access controls, and
                          authorization           integrity checks

  Repudiation             A user denies           Secure, time-stamped
                          performing an action    audit logs

  Information Disclosure  Sensitive data is       Encryption,
                          exposed                 least-privilege access,
                                                  and safe error handling

  Denial of Service       The application is      Rate limiting,
                          overwhelmed with        monitoring, and
                          requests                resource controls

  Elevation of Privilege  A user gains            Role-based access
                          permissions beyond      control and regular
                          their role              permission reviews
  -----------------------------------------------------------------------

These are potential threats identified for the modeled application; they
are not confirmed vulnerabilities.

## 6. Preliminary Checks and Observed Results

The following commands were run on the Windows host:

  ---------------------------------------------------------------------------------
  Check                   Command                           Observation
  ----------------------- --------------------------------- -----------------------
  Localhost connectivity  `ping 127.0.0.1`                  4 packets sent, 4
                                                            received, 0% loss

  Internet reachability   `ping 8.8.8.8`                    Replies received

  DNS resolution          `nslookup google.com`             DNS lookup returned
                                                            addresses

  Network connection      `netstat -ano`                    Command completed; this
  listing                                                   alone does not
                                                            establish that the host
                                                            is secure

  LAB-01 port check       `netstat -ano \| findstr :8080`   No output; no matching
                                                            listener was shown

  LAB-01 HTTP check       `curl http://127.0.0.1:8080`      Failed to connect

  LAB-02 reachability     `ping 192.168.56.20`              Destination host
                                                            unreachable / request
                                                            timed out
  ---------------------------------------------------------------------------------

### Interpretation

-   The localhost ping succeeded, confirming a response from the local
    TCP/IP stack.
-   The internet ping and DNS lookup succeeded at the time of the
    checks.
-   LAB-01 was not accepting connections on port 8080 during the checks.
-   LAB-02 was not reachable from the host during the checks.
-   The Ubuntu VM was powered off and its operating system had not been
    installed.

These results describe the environment at the time of checking. They do
not prove that the lab assets are secure or vulnerable.

## 7. Limitations and Next Steps

The lab services were not running or reachable, and the Ubuntu VM was
not yet installed. Therefore, application testing, vulnerability
scanning, exploitation checks, and validation of remediation were not
completed.

Possible next steps, subject to explicit authorization and lab
availability:

1.  Install and start the approved Ubuntu lab environment.
2.  Confirm that LAB-01 and LAB-02 are available and within scope.
3.  Perform only the tests permitted by the rules of engagement.
4.  Record reproducible findings, evidence, impact, and recommended
    remediation.
5.  Update this report with actual results; do not report unperformed
    tests as completed.

## 8. Conclusion

This task provided practical experience in documenting an authorized
testing scope, preparing an asset inventory, creating a basic data-flow
model, identifying potential STRIDE threats, and recording preliminary
network connectivity observations.

**Note:** This repository is an educational internship submission. All
observations are limited to the checks explicitly recorded above.
