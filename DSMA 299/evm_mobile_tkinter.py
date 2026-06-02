import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
from evm_core import Election
import os
from datetime import datetime


class EVMApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Nepal PM Election 2028 - Electronic Voting Machine")
        self.root.geometry("600x700")
        self.root.resizable(False, False)
        
        self.election = Election()
        self.vote_file = os.path.join(os.path.expanduser("~"), ".evm_votes", "election_votes.txt")
        self.result_file = os.path.join(os.path.expanduser("~"), ".evm_votes", "election_results.txt")
        self.election.ensure_vote_file(self.vote_file)
        
        self.current_voter_id = None
        self.current_screen = None
        
        self.show_main_menu()
    
    def clear_screen(self):
        """Clear all widgets from the root window"""
        for widget in self.root.winfo_children():
            widget.destroy()
    
    def show_main_menu(self):
        """Display the main menu screen"""
        self.clear_screen()
        self.current_screen = "menu"
        
        frame = ttk.Frame(self.root, padding="20")
        frame.pack(fill=tk.BOTH, expand=True)
        
        # Title
        title = ttk.Label(frame, text="Nepal PM Election 2028", font=("Arial", 24, "bold"))
        title.pack(pady=10)
        
        subtitle = ttk.Label(frame, text="Electronic Voting Machine", font=("Arial", 14))
        subtitle.pack(pady=5)
        
        # Buttons
        button_frame = ttk.Frame(frame)
        button_frame.pack(pady=30, fill=tk.BOTH, expand=True)
        
        btn_vote = ttk.Button(button_frame, text="1. Cast Your Vote", 
                             command=self.show_voter_id_screen, width=30)
        btn_vote.pack(pady=10)
        
        btn_results = ttk.Button(button_frame, text="2. View Results", 
                                command=self.show_results_screen, width=30)
        btn_results.pack(pady=10)
        
        btn_exit = ttk.Button(button_frame, text="3. Exit App", 
                             command=self.root.quit, width=30)
        btn_exit.pack(pady=10)
    
    def show_voter_id_screen(self):
        """Display voter ID entry screen"""
        self.clear_screen()
        self.current_screen = "voter_id"
        
        frame = ttk.Frame(self.root, padding="20")
        frame.pack(fill=tk.BOTH, expand=True)
        
        # Title
        title = ttk.Label(frame, text="Nepal PM Election 2028", font=("Arial", 20, "bold"))
        title.pack(pady=10)
        
        subtitle = ttk.Label(frame, text="Enter Your Voter ID", font=("Arial", 16, "bold"))
        subtitle.pack(pady=20)
        
        # Input
        ttk.Label(frame, text="Voter ID:", font=("Arial", 12)).pack(pady=5)
        voter_id_var = tk.StringVar()
        entry = ttk.Entry(frame, textvariable=voter_id_var, font=("Arial", 12), width=30)
        entry.pack(pady=10)
        entry.focus()
        
        # Buttons
        button_frame = ttk.Frame(frame)
        button_frame.pack(pady=20, fill=tk.BOTH)
        
        def proceed():
            voter_id = voter_id_var.get().strip()
            if not voter_id:
                messagebox.showerror("Error", "Please enter your Voter ID")
                return
            self.current_voter_id = voter_id
            self.show_vote_screen()
        
        btn_proceed = ttk.Button(button_frame, text="Proceed to Voting", command=proceed, width=30)
        btn_proceed.pack(pady=5)
        
        btn_back = ttk.Button(button_frame, text="Back to Menu", 
                             command=self.show_main_menu, width=30)
        btn_back.pack(pady=5)
    
    def show_vote_screen(self):
        """Display candidate selection screen"""
        self.clear_screen()
        self.current_screen = "vote"
        
        frame = ttk.Frame(self.root, padding="10")
        frame.pack(fill=tk.BOTH, expand=True)
        
        # Voter ID display
        voter_label = ttk.Label(frame, text=f"Voter ID: {self.current_voter_id}", 
                               font=("Arial", 12, "bold"), background="lightblue", 
                               padding="5")
        voter_label.pack(fill=tk.X, pady=5)
        
        # Title
        title = ttk.Label(frame, text="Select Your Candidate:", font=("Arial", 14, "bold"))
        title.pack(pady=10)
        
        # Candidates in scrollable frame
        canvas = tk.Canvas(frame, bg="white", highlightthickness=0)
        scrollbar = ttk.Scrollbar(frame, orient="vertical", command=canvas.yview)
        scrollable_frame = ttk.Frame(canvas, padding="5")
        
        scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )
        
        canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        
        # Add candidate buttons
        for cid, candidate in self.election.candidates.items():
            btn = ttk.Button(
                scrollable_frame,
                text=f"{cid}. {candidate['flag']} {candidate['name']}\n{candidate['party']}",
                width=45,
                command=lambda c=cid: self.cast_vote(c)
            )
            btn.pack(pady=5)
        
        canvas.pack(side="left", fill=tk.BOTH, expand=True)
        scrollbar.pack(side="right", fill="y")
        
        # Bottom buttons
        button_frame = ttk.Frame(frame)
        button_frame.pack(fill=tk.X, pady=10)
        
        btn_finish = ttk.Button(button_frame, text="Finish Voting", 
                               command=self.finish_voting, width=28)
        btn_finish.pack(side=tk.LEFT, padx=5)
        
        btn_back = ttk.Button(button_frame, text="Back to Menu", 
                             command=self.goto_menu, width=28)
        btn_back.pack(side=tk.LEFT, padx=5)
    
    def cast_vote(self, candidate_id):
        """Record a vote"""
        if not self.current_voter_id:
            messagebox.showerror("Error", "Voter ID not set")
            return
        
        success, payload = self.election.cast_vote(candidate_id, self.current_voter_id)
        if success:
            self.election.save_vote_record(payload, self.vote_file)
            candidate_info = f"{payload['flag']} {payload['candidate_name']}\n({payload['party']})"
            messagebox.showinfo("Vote Recorded", 
                              f"Successfully voted for:\n{candidate_info}\n\nVoter ID: {self.current_voter_id}")
        else:
            messagebox.showerror("Error", payload)
    
    def finish_voting(self):
        """Complete voting and return to menu"""
        self.current_voter_id = None
        messagebox.showinfo("Thank You", 
                          "Your vote has been recorded.\nThank you for voting!")
        self.show_main_menu()
    
    def goto_menu(self):
        """Return to main menu"""
        self.current_voter_id = None
        self.show_main_menu()
    
    def show_results_screen(self):
        """Display election results"""
        self.clear_screen()
        self.current_screen = "results"
        
        frame = ttk.Frame(self.root, padding="10")
        frame.pack(fill=tk.BOTH, expand=True)
        
        # Title
        title = ttk.Label(frame, text="Election Results", font=("Arial", 16, "bold"))
        title.pack(pady=10)
        
        # Results display
        results_text = scrolledtext.ScrolledText(frame, height=15, width=70, 
                                                font=("Courier", 10))
        results_text.pack(fill=tk.BOTH, expand=True, pady=10)
        results_text.config(state=tk.DISABLED)
        
        # Generate results text
        results_output = "="*70 + "\n"
        results_output += "NEPAL PRIME MINISTER ELECTION 2028 - RESULTS\n"
        results_output += f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n"
        results_output += "="*70 + "\n\n"
        results_output += f"Total Votes Cast: {self.election.total_voters}\n\n"
        results_output += "-"*70 + "\n"
        results_output += f"{'Flag':<5} {'Candidate':<20} {'Party':<25} {'Votes':<8} {'%':<5}\n"
        results_output += "-"*70 + "\n"
        
        for result in self.election.get_results():
            results_output += f"{result['flag']:<5} {result['name']:<20} {result['party']:<25} "
            results_output += f"{result['votes']:<8} {result['percentage']:.1f}%\n"
        
        results_output += "-"*70 + "\n"
        results_output += self.election.get_winner_text() + "\n"
        
        results_text.config(state=tk.NORMAL)
        results_text.insert(tk.END, results_output)
        results_text.config(state=tk.DISABLED)
        
        # Buttons
        button_frame = ttk.Frame(frame)
        button_frame.pack(fill=tk.X, pady=10)
        
        def refresh_results():
            self.show_results_screen()
        
        def export_results():
            self.election.export_results(self.result_file)
            messagebox.showinfo("Success", f"Results exported to\n{self.result_file}")
        
        btn_refresh = ttk.Button(button_frame, text="Refresh", 
                                command=refresh_results, width=20)
        btn_refresh.pack(side=tk.LEFT, padx=5)
        
        btn_export = ttk.Button(button_frame, text="Export Results", 
                               command=export_results, width=20)
        btn_export.pack(side=tk.LEFT, padx=5)
        
        btn_back = ttk.Button(button_frame, text="Back to Menu", 
                             command=self.show_main_menu, width=20)
        btn_back.pack(side=tk.LEFT, padx=5)


if __name__ == "__main__":
    root = tk.Tk()
    app = EVMApp(root)
    root.mainloop()
