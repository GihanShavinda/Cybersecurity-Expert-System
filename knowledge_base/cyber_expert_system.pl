% ---------------- Cybersecurity Expert System ----------------
% Knowledge Base for Cyber Expert System GUI
% 30+ rules for host, network, file, login, email threats

% Host-Level Threats
problem(malware) :-
    system_behavior(slow_performance),
    process_detected(suspicious_executable).

problem(ransomware_activity) :-
    system_behavior(unexpected_shutdown),
    file_detected(encrypted_files_detected).

problem(keylogger_detected) :-
    process_detected(keylogger_detected),
    login_attempt(failed_multiple_login).

problem(trojan_detected) :-
    process_detected(suspicious_executable),
    system_behavior(antivirus_alert).    

problem(rootkit_detected) :-
    process_detected(hidden_process_detected),
    file_detected(disk_usage_unusual).

% Network-Level Threats
problem(ddos_attack) :-
    network_activity(high_traffic),
    network_activity(network_scan_detected).



problem(port_scanning) :-
    network_activity(unusual_ports_detected),
    network_activity(network_scan_detected).

problem(unauthorized_access) :-
    login_attempt(failed_multiple_login),
    login_attempt(successful_unusual_time_login).

problem(mitm_attack) :-
    network_activity(intercepted_traffic),
    network_activity(high_traffic).

problem(network_intrusion) :-
    network_activity(unusual_ports_detected),
    system_behavior(antivirus_alert).

% File System Threats
problem(data_leak) :-
    file_detected(sensitive_data_exfiltrated),
    file_detected(disk_usage_unusual).

problem(file_encryption_risk) :-
    file_detected(encrypted_files_detected),
    system_behavior(slow_performance).

problem(unusual_disk_activity) :-
    file_detected(disk_usage_unusual),
    system_behavior(unexpected_shutdown).

% Login Threats
problem(brute_force_login) :-
    login_attempt(failed_multiple_login),
    system_behavior(slow_performance).



problem(insider_threat) :-
    login_attempt(successful_unusual_time_login),
    login_attempt(unauthorized_file_access).

problem(account_compromise) :-
    login_attempt(successful_unusual_time_login),
    network_activity(network_scan_detected).

% Email/Phishing Threats
problem(phishing_attempt) :-
    email_received(phishing_link_received),
    email_received(suspicious_email_clicked).

problem(social_engineering_attack) :-
    email_received(phishing_link_received),
    login_attempt(failed_multiple_login).

problem(malicious_email_exploit) :-
    email_received(suspicious_email_clicked),
    system_behavior(antivirus_alert).

% Combined Threats / Complex Rules
problem(advanced_persistent_threat) :-
    system_behavior(slow_performance),
    network_activity(high_traffic),
    process_detected(hidden_process_detected).

problem(multi_vector_attack) :-
    process_detected(suspicious_executable),
    network_activity(intercepted_traffic),
    file_detected(encrypted_files_detected).

problem(critical_system_compromise) :-
    login_attempt(unauthorized_file_access),
    network_activity(network_scan_detected),
    email_received(phishing_link_received).

problem(coordinated_attack) :-
    system_behavior(unexpected_shutdown),
    network_activity(high_traffic),
    process_detected(keylogger_detected).

% Monitoring / Unknown Threat
problem(unknown_threat) :-
    \+ system_behavior(_),
    \+ network_activity(_),
    \+ process_detected(_),
    \+ file_detected(_),
    \+ login_attempt(_),
    \+ email_received(_).

% Optional: Suggestions (can be queried from Python)
suggestion(malware, "Run a full system scan and isolate the infected system.").
suggestion(ransomware_activity, "Disconnect network, restore backups, and update security policies.").
suggestion(keylogger_detected, "Change all passwords and monitor for suspicious login attempts.").
suggestion(phishing_attempt, "Do not click links, notify users, and report to IT security.").
suggestion(ddos_attack, "Monitor network traffic, apply rate limiting and firewall rules.").

