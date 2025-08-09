LeosProudDad/TrainingMontage.gitWeek 1 — Enumeration Core Skills

Goal: Build muscle memory for service discovery and basic exploitation.

Day 1 – Nmap Mastery

    Learn and practice:

        Fast scans: nmap -T4 -p-

        Service/version detection: nmap -sV

        Script scans: nmap --script vuln

    Drill: Scan 5 target IPs and document all services.

Day 2 – SMB & Windows Enum

    Tools: enum4linux-ng, smbclient, crackmapexec.

    Practice listing shares, users, and pulling files.

    Drill: Automate SMB enumeration after detecting port 445.

Day 3 – Linux/Unix Enum

    SSH banner grabs: nc, ssh -v.

    NFS enum: showmount -e, mount shares.

    Drill: Script to detect NFS and auto-mount.

Day 4 – Web Enumeration Basics

    gobuster / ffuf for dirs and vhosts.

    whatweb / nikto for tech detection.

    Drill: Scan 3 web targets, find hidden dirs, identify CMS.

Day 5 – DNS & Mail

    dig, host, dnsrecon.

    SMTP: nc, smtp-user-enum.

    Drill: Given a domain, enumerate subdomains, MX, TXT records.

Day 6 – SNMP & Databases

    snmpwalk, default community strings.

    MySQL: mysql -u root -h target -p, enumerate dbs.

    Drill: Write a script to detect DB ports and pull db list.

Day 7 – Review & Speed Run

    Pick 3 random VulnHub or HackTheBox easy boxes.

    Try to fully enumerate each in <1 hour.

Week 2 — Automation & Advanced Workflows

Goal: Chain enumeration steps into efficient scripts.

Day 8 – Bash Scripting

    Automate: nmap → detect service → call relevant tool.

    Parse nmap XML output with xmllint or grep.

Day 9 – Python for Parsing

    Use subprocess to run tools.

    Parse tool output for creds, URLs, ports.

    Build mini “auto-enum” script.

Day 10 – Web Automation

    Automate gobuster/ffuf with wordlists.

    Auto-check discovered dirs for known vuln patterns.

Day 11 – OSINT Automation

    subfinder, theHarvester, GitHub dorking.

    Script to dump all results into one file.

Day 12 – Loot Extraction

    Automate search for *.txt, *.conf, and keywords like “password” across shares or dumps.

    Practice with grep -r and regex.

Day 13 – Full Workflow Test

    Pick 2 boxes, run only your scripts for enum.

    Measure time saved vs manual.

Day 14 – CTF Simulation

    Simulate comp conditions: 2–3 targets, 4 hours max.

    Use only your playbook and scripts.# TrainingMontage
