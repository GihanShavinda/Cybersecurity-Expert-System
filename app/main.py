import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
from pyswip import Prolog

class CyberExpertSystemGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Automated Cybersecurity Expert System 🛡️")
        self.root.geometry("900x650")
        self.root.configure(bg="#E8E8E8")
        
        # Test case counter
        self.test_case_number = 1

        # Connect to Prolog
        self.prolog = Prolog()
        try:
            self.prolog.consult("knowledge_base/cyber_expert_system.pl")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to load Prolog file: {str(e)}")
            return

        # Main container with two columns
        main_container = tk.Frame(root, bg="#E8E8E8")
        main_container.pack(fill="both", expand=True, padx=10, pady=10)

        # Left Panel - Input Section
        left_panel = tk.Frame(main_container, bg="#E8E8E8")
        left_panel.grid(row=0, column=0, sticky="nsew", padx=(0, 5))

        # Right Panel - Results Section
        right_panel = tk.Frame(main_container, bg="#E8E8E8")
        right_panel.grid(row=0, column=1, sticky="nsew", padx=(5, 0))

        main_container.columnconfigure(0, weight=1)
        main_container.columnconfigure(1, weight=1)
        main_container.rowconfigure(0, weight=1)

        # Create left panel content
        self.create_left_panel(left_panel)
        
        # Create right panel content
        self.create_right_panel(right_panel)

    def create_section_frame(self, parent, title):
        """Create a collapsible section frame"""
        frame = tk.LabelFrame(
            parent,
            text=f"● {title}",
            font=("Segoe UI", 10, "bold"),
            bg="#F0F0F0",
            fg="#333333",
            relief="groove",
            bd=1
        )
        frame.pack(fill="x", padx=5, pady=5)
        return frame

    def create_left_panel(self, parent):
        """Create the left input panel"""
        # Title with test case number
        title_frame = tk.Frame(parent, bg="#4A90E2", height=40)
        title_frame.pack(fill="x", pady=(0, 10))
        title_frame.pack_propagate(False)
        
        self.title_label = tk.Label(
            title_frame,
            text=f"Test Case #{self.test_case_number:02d}",
            font=("Segoe UI", 14, "bold"),
            bg="#4A90E2",
            fg="white"
        )
        self.title_label.pack(pady=8)

        # Scrollable canvas for inputs
        canvas = tk.Canvas(parent, bg="#E8E8E8", highlightthickness=0)
        scrollbar = ttk.Scrollbar(parent, orient="vertical", command=canvas.yview)
        scroll_frame = tk.Frame(canvas, bg="#E8E8E8")

        scroll_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )

        canvas.create_window((0, 0), window=scroll_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)

        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        # Basic Information Section
        basic_frame = self.create_section_frame(scroll_frame, "Basic Information")
        basic_content = tk.Frame(basic_frame, bg="#F0F0F0")
        basic_content.pack(fill="x", padx=10, pady=5)

        # System Name
        tk.Label(basic_content, text="System Name:", bg="#F0F0F0", font=("Segoe UI", 9)).grid(row=0, column=0, sticky="w", pady=3)
        self.system_name = tk.Entry(basic_content, width=30, font=("Segoe UI", 9))
        self.system_name.grid(row=0, column=1, sticky="ew", pady=3, padx=(5, 0))

        # System Type
        tk.Label(basic_content, text="System Type:", bg="#F0F0F0", font=("Segoe UI", 9)).grid(row=1, column=0, sticky="w", pady=3)
        self.system_type = ttk.Combobox(basic_content, values=["Website", "Workstation", "Network Device", "IoT Device"], 
                                       state="readonly", font=("Segoe UI", 9), width=28)
        self.system_type.grid(row=1, column=1, sticky="ew", pady=3, padx=(5, 0))
        self.system_type.set("Website")

        basic_content.columnconfigure(1, weight=1)

        # System Behavior Section
        behavior_frame = self.create_section_frame(scroll_frame, "System Behavior")
        behavior_content = tk.Frame(behavior_frame, bg="#F0F0F0")
        behavior_content.pack(fill="x", padx=10, pady=5)

        tk.Label(behavior_content, text="Performance:", bg="#F0F0F0", font=("Segoe UI", 9)).grid(row=0, column=0, sticky="w", pady=3)
        self.performance = ttk.Combobox(behavior_content, values=["normal", "slow_performance", "unexpected_shutdown"], 
                                       state="readonly", font=("Segoe UI", 9), width=28)
        self.performance.grid(row=0, column=1, sticky="ew", pady=3, padx=(5, 0))
        self.performance.set("normal")

        tk.Label(behavior_content, text="Security Alert:", bg="#F0F0F0", font=("Segoe UI", 9)).grid(row=1, column=0, sticky="w", pady=3)
        self.security_alert = ttk.Combobox(behavior_content, values=["none", "malware_alert", "ransomware_activity"], 
                                          state="readonly", font=("Segoe UI", 9), width=28)
        self.security_alert.grid(row=1, column=1, sticky="ew", pady=3, padx=(5, 0))
        self.security_alert.set("none")

        behavior_content.columnconfigure(1, weight=1)

        # Network Activity Section
        network_frame = self.create_section_frame(scroll_frame, "Network Activity")
        network_content = tk.Frame(network_frame, bg="#F0F0F0")
        network_content.pack(fill="x", padx=10, pady=5)

        tk.Label(network_content, text="Traffic Level:", bg="#F0F0F0", font=("Segoe UI", 9)).grid(row=0, column=0, sticky="w", pady=3)
        self.traffic = ttk.Combobox(network_content, values=["normal", "high_traffic"], 
                                   state="readonly", font=("Segoe UI", 9), width=28)
        self.traffic.grid(row=0, column=1, sticky="ew", pady=3, padx=(5, 0))
        self.traffic.set("normal")

        tk.Label(network_content, text="Network Scan:", bg="#F0F0F0", font=("Segoe UI", 9)).grid(row=1, column=0, sticky="w", pady=3)
        self.network_scan = ttk.Combobox(network_content, values=["none", "unusual_ports_detected", "network_scan_detected", "intercepted_traffic"], 
                                        state="readonly", font=("Segoe UI", 9), width=28)
        self.network_scan.grid(row=1, column=1, sticky="ew", pady=3, padx=(5, 0))
        self.network_scan.set("none")

        network_content.columnconfigure(1, weight=1)

        # Process Detection Section
        process_frame = self.create_section_frame(scroll_frame, "Process Detection")
        process_content = tk.Frame(process_frame, bg="#F0F0F0")
        process_content.pack(fill="x", padx=10, pady=5)

        tk.Label(process_content, text="Suspicious Process:", bg="#F0F0F0", font=("Segoe UI", 9)).grid(row=0, column=0, sticky="w", pady=3)
        self.process = ttk.Combobox(process_content, values=["none", "keylogger_detected", "suspicious_executable", "hidden_process_detected"], 
                                   state="readonly", font=("Segoe UI", 9), width=28)
        self.process.grid(row=0, column=1, sticky="ew", pady=3, padx=(5, 0))
        self.process.set("none")

        process_content.columnconfigure(1, weight=1)

        # File System Section
        file_frame = self.create_section_frame(scroll_frame, "File System")
        file_content = tk.Frame(file_frame, bg="#F0F0F0")
        file_content.pack(fill="x", padx=10, pady=5)

        tk.Label(file_content, text="File Status:", bg="#F0F0F0", font=("Segoe UI", 9)).grid(row=0, column=0, sticky="w", pady=3)
        self.file_status = ttk.Combobox(file_content, values=["normal", "encrypted_files_detected", "disk_usage_unusual", "sensitive_data_exfiltrated"], 
                                       state="readonly", font=("Segoe UI", 9), width=28)
        self.file_status.grid(row=0, column=1, sticky="ew", pady=3, padx=(5, 0))
        self.file_status.set("normal")

        file_content.columnconfigure(1, weight=1)

        # Login Activity Section
        login_frame = self.create_section_frame(scroll_frame, "Login Activity")
        login_content = tk.Frame(login_frame, bg="#F0F0F0")
        login_content.pack(fill="x", padx=10, pady=5)

        tk.Label(login_content, text="Login Status:", bg="#F0F0F0", font=("Segoe UI", 9)).grid(row=0, column=0, sticky="w", pady=3)
        self.login_status = ttk.Combobox(login_content, values=["normal", "failed_multiple_login", "successful_unusual_time_login", "unauthorized_file_access"], 
                                        state="readonly", font=("Segoe UI", 9), width=28)
        self.login_status.grid(row=0, column=1, sticky="ew", pady=3, padx=(5, 0))
        self.login_status.set("normal")

        login_content.columnconfigure(1, weight=1)

        # Email Activity Section
        email_frame = self.create_section_frame(scroll_frame, "Email Activity")
        email_content = tk.Frame(email_frame, bg="#F0F0F0")
        email_content.pack(fill="x", padx=10, pady=5)

        tk.Label(email_content, text="Email Status:", bg="#F0F0F0", font=("Segoe UI", 9)).grid(row=0, column=0, sticky="w", pady=3)
        self.email_status = ttk.Combobox(email_content, values=["normal", "phishing_link_received", "suspicious_email_clicked"], 
                                        state="readonly", font=("Segoe UI", 9), width=28)
        self.email_status.grid(row=0, column=1, sticky="ew", pady=3, padx=(5, 0))
        self.email_status.set("normal")

        email_content.columnconfigure(1, weight=1)

    def update_test_case_label(self):
        """Update the test case number label"""
        self.title_label.config(text=f"Test Case #{self.test_case_number:02d}")

    def create_right_panel(self, parent):
        """Create the right results panel"""
        # Key Metrics Section
        metrics_frame = self.create_section_frame(parent, "Your Key Metrics")
        self.metrics_text = scrolledtext.ScrolledText(
            metrics_frame,
            height=8,
            wrap=tk.WORD,
            font=("Segoe UI", 9),
            bg="white",
            relief="flat"
        )
        self.metrics_text.pack(fill="both", expand=True, padx=10, pady=5)

        # Recommendations Section
        rec_frame = self.create_section_frame(parent, "Recommendations & Targets")
        self.recommendations_text = scrolledtext.ScrolledText(
            rec_frame,
            height=10,
            wrap=tk.WORD,
            font=("Segoe UI", 9),
            bg="white",
            relief="flat"
        )
        self.recommendations_text.pack(fill="both", expand=True, padx=10, pady=5)

        # Conflicts Section
        conflicts_frame = self.create_section_frame(parent, "Conflicts & Suggestions")
        self.conflicts_text = scrolledtext.ScrolledText(
            conflicts_frame,
            height=6,
            wrap=tk.WORD,
            font=("Segoe UI", 9),
            bg="white",
            relief="flat"
        )
        self.conflicts_text.pack(fill="both", expand=True, padx=10, pady=5)

        # Action Buttons
        btn_frame = tk.Frame(parent, bg="#E8E8E8")
        btn_frame.pack(fill="x", pady=10)

        tk.Button(
            btn_frame,
            text="Diagnose Threat",
            font=("Segoe UI", 10, "bold"),
            bg="#4A90E2",
            fg="white",
            activebackground="#357ABD",
            relief="flat",
            command=self.run_diagnosis,
            width=18,
            height=2
        ).pack(side="left", padx=5)

        tk.Button(
            btn_frame,
            text="New Test Case",
            font=("Segoe UI", 10, "bold"),
            bg="#27AE60",
            fg="white",
            activebackground="#229954",
            relief="flat",
            command=self.new_test_case,
            width=18,
            height=2
        ).pack(side="left", padx=5)

        tk.Button(
            btn_frame,
            text="Clear All",
            font=("Segoe UI", 10, "bold"),
            bg="#E74C3C",
            fg="white",
            activebackground="#C0392B",
            relief="flat",
            command=self.reset_selection,
            width=18,
            height=2
        ).pack(side="left", padx=5)

    def new_test_case(self):
        """Create a new test case by incrementing counter and clearing fields"""
        self.test_case_number += 1
        self.update_test_case_label()
        self.reset_selection()

    def reset_selection(self):
        """Reset all selections"""
        self.system_name.delete(0, tk.END)
        self.system_type.set("Website")
        self.performance.set("normal")
        self.security_alert.set("none")
        self.traffic.set("normal")
        self.network_scan.set("none")
        self.process.set("none")
        self.file_status.set("normal")
        self.login_status.set("normal")
        self.email_status.set("normal")
        
        self.metrics_text.delete(1.0, tk.END)
        self.recommendations_text.delete(1.0, tk.END)
        self.conflicts_text.delete(1.0, tk.END)
        
        # Clear Prolog facts
        self.prolog.retractall("system_behavior(_)")
        self.prolog.retractall("network_activity(_)")
        self.prolog.retractall("process_detected(_)")
        self.prolog.retractall("file_detected(_)")
        self.prolog.retractall("login_attempt(_)")
        self.prolog.retractall("email_received(_)")

    def run_diagnosis(self):
        """Run the diagnosis based on selected options"""
        # Clear previous facts
        self.prolog.retractall("system_behavior(_)")
        self.prolog.retractall("network_activity(_)")
        self.prolog.retractall("process_detected(_)")
        self.prolog.retractall("file_detected(_)")
        self.prolog.retractall("login_attempt(_)")
        self.prolog.retractall("email_received(_)")

        # Clear output areas
        self.metrics_text.delete(1.0, tk.END)
        self.recommendations_text.delete(1.0, tk.END)
        self.conflicts_text.delete(1.0, tk.END)

        # Assert facts based on selections
        if self.performance.get() != "normal":
            self.prolog.assertz(f"system_behavior({self.performance.get()})")
        
        if self.security_alert.get() != "none":
            alert = self.security_alert.get()
            if alert == "malware_alert":
                alert = "antivirus_alert"
            self.prolog.assertz(f"system_behavior({alert})")
        
        if self.traffic.get() != "normal":
            self.prolog.assertz(f"network_activity({self.traffic.get()})")
        
        if self.network_scan.get() != "none":
            self.prolog.assertz(f"network_activity({self.network_scan.get()})")
        
        if self.process.get() != "none":
            self.prolog.assertz(f"process_detected({self.process.get()})")
        
        if self.file_status.get() != "normal":
            self.prolog.assertz(f"file_detected({self.file_status.get()})")
        
        if self.login_status.get() != "normal":
            self.prolog.assertz(f"login_attempt({self.login_status.get()})")
        
        if self.email_status.get() != "normal":
            self.prolog.assertz(f"email_received({self.email_status.get()})")

        # Query Prolog
        try:
            results = list(self.prolog.query("problem(X)"))
            
            # Display Key Metrics
            system_name = self.system_name.get() or "Unnamed System"
            self.metrics_text.insert(tk.END, f"Test Case: #{self.test_case_number:02d}\n")
            self.metrics_text.insert(tk.END, f"System: {system_name}\n")
            self.metrics_text.insert(tk.END, f"Type: {self.system_type.get()}\n\n")
            
            if results:
                self.metrics_text.insert(tk.END, f"⚠️ Threats Detected: {len(results)}\n")
                self.metrics_text.insert(tk.END, f"Risk Level: HIGH\n")
                
                # Display Recommendations
                self.recommendations_text.insert(tk.END, "🔒 DETECTED THREATS:\n\n")
                for i, res in enumerate(results, 1):
                    threat = res["X"].replace("_", " ").title()
                    self.recommendations_text.insert(tk.END, f"{i}. {threat}\n")
                
                self.recommendations_text.insert(tk.END, "\n📋 RECOMMENDED ACTIONS:\n\n")
                self.recommendations_text.insert(tk.END, "• Immediately isolate affected system\n")
                self.recommendations_text.insert(tk.END, "• Run full system scan\n")
                self.recommendations_text.insert(tk.END, "• Review security logs\n")
                self.recommendations_text.insert(tk.END, "• Update security policies\n")
                self.recommendations_text.insert(tk.END, "• Monitor network traffic\n")
                
                # Display Conflicts/Warnings
                self.conflicts_text.insert(tk.END, "⚡ URGENT: Multiple security indicators detected.\n\n")
                self.conflicts_text.insert(tk.END, "Suggestion: Contact your security team immediately.\n")
                self.conflicts_text.insert(tk.END, "Enable enhanced monitoring and logging.")
            else:
                self.metrics_text.insert(tk.END, "✓ Threats Detected: 0\n")
                self.metrics_text.insert(tk.END, "Risk Level: LOW\n")
                
                self.recommendations_text.insert(tk.END, "✓ No immediate threats detected.\n\n")
                self.recommendations_text.insert(tk.END, "Continue regular security monitoring and maintain best practices.")
                
                self.conflicts_text.insert(tk.END, "✓ No conflicts detected.\n\n")
                self.conflicts_text.insert(tk.END, "System appears to be operating normally.")
                
        except Exception as e:
            self.conflicts_text.insert(tk.END, f"⚠️ Error: {str(e)}")

if __name__ == "__main__":
    root = tk.Tk()
    app = CyberExpertSystemGUI(root)
    root.mainloop()