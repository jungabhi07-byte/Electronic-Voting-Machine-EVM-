import os
import time
from datetime import datetime

class EVMSimulator:
    def __init__(self):
        self.candidates = {
            1: "Rabi Lamichhane (Rastriya Swatantra Party)",
            2: "Sher Bahadur Deuba (Nepali Congress)",
            3: "Puspa Kamal Dahal (Maoist Centre)",
            4: "Khadga Prasad Oli (CPN-UML)",
            5: "Madhav Kumar Nepal (CPN-Unified Socialist)",
            6: "Upendra Yadav (Janata Samajbadi Party)",
            7: "NOTA (None of The Above)"
        }
        self.votes = {c_id: 0 for c_id in self.candidates}
        self.total_voters = 0
        self.vote_log = []  # Store vote records for TXT file

    def clear_screen(self):
        os.system('clear')  # Use 'cls' if on Windows

    def display_ballot(self):
        self.clear_screen()
        print("\n" + "="*60)
        print("   NEPAL PRIME MINISTER ELECTION 2028")
        print("   ELECTRONIC VOTING MACHINE (EVM)")
        print("="*60)
        print("\nCANDIDATES:\n")
        for c_id, name in self.candidates.items():
            print(f"  {c_id}. {name}")
        print("\n" + "-"*60)
        print("  Instructions: Enter candidate number (1-7)")
        print("-"*60)

    def cast_vote(self):
        self.display_ballot()
        
        try:
            choice = int(input("\n  Your vote: "))
            if choice in self.candidates:
                self.votes[choice] += 1
                self.total_voters += 1
                
                # Store vote record
                vote_record = {
                    'timestamp': datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                    'candidate_id': choice,
                    'candidate_name': self.candidates[choice]
                }
                self.vote_log.append(vote_record)
                self.save_vote_to_file(vote_record)
                
                print(f"\n  ✓ Successfully voted for: {self.candidates[choice]}")
                print("  Thank you for participating in the election!")
                time.sleep(2)
                return True
            else:
                print("\n  ✗ Invalid choice! Please select 1-7 only.")
                time.sleep(1.5)
                return False
        except ValueError:
            print("\n  ✗ Invalid input! Please enter a number (1-7).")
            time.sleep(1.5)
            return False

    def save_vote_to_file(self, vote_record):
        """Save each vote to a text file"""
        with open("election_votes.txt", "a") as f:
            f.write(f"[{vote_record['timestamp']}] ")
            f.write(f"Candidate #{vote_record['candidate_id']}: ")
            f.write(f"{vote_record['candidate_name']}\n")

    def show_results(self):
        self.clear_screen()
        print("\n" + "="*60)
        print("   OFFICIAL ELECTION RESULTS")
        print("   NEPAL PRIME MINISTER ELECTION 2028")
        print("="*60)
        print(f"\nTotal Votes Cast: {self.total_voters}\n")
        print("-"*60)
        print(f"{'Candidate Name':<35} {'Votes':<10} {'Percentage':<10}")
        print("-"*60)
        
        for c_id, name in self.candidates.items():
            cnt = self.votes[c_id]
            percent = (cnt / self.total_voters * 100) if self.total_voters > 0 else 0
            print(f"{name:<35} {cnt:<10} {percent:.1f}%")
        
        print("-"*60)
        
        # Determine winner
        if self.total_voters > 0:
            max_votes = max(self.votes.values())
            winners = [name for c_id, name in self.candidates.items() 
                      if self.votes[c_id] == max_votes and c_id != 7]  # Exclude NOTA
            
            if winners and max_votes > 0:
                if len(winners) == 1:
                    print(f"\n  🏆 WINNER: {winners[0]} with {max_votes} votes")
                else:
                    print(f"\n  🤝 TIE between: {', '.join(winners)} with {max_votes} votes each")
            else:
                print("\n  📊 NOTA has the highest votes. Re-election recommended!")
        
        print("\n" + "="*60)
        print("\nPress Enter to return to main menu...")
        input()

    def view_vote_log(self):
        """View all votes from the text file"""
        self.clear_screen()
        print("\n" + "="*60)
        print("   VOTE LOG HISTORY")
        print("="*60)
        
        try:
            with open("election_votes.txt", "r") as f:
                content = f.read()
                if content:
                    print("\n" + content)
                else:
                    print("\n  No votes have been cast yet.")
        except FileNotFoundError:
            print("\n  No vote log file found. No votes have been cast yet.")
        
        print("\n" + "="*60)
        print("\nPress Enter to return to main menu...")
        input()

    def reset_election(self, admin_key):
        """Reset the entire election (admin only)"""
        if admin_key != "admin123":
            print("\n  ✗ Unauthorized access!")
            time.sleep(1.5)
            return False
        
        self.clear_screen()
        print("\n" + "="*60)
        print("   ⚠️  ELECTION RESET CONFIRMATION")
        print("="*60)
        print("\n  This will delete ALL votes and reset the election.")
        confirm = input("\n  Type 'RESET' to confirm: ")
        
        if confirm == "RESET":
            self.votes = {c_id: 0 for c_id in self.candidates}
            self.total_voters = 0
            self.vote_log = []
            
            # Clear the vote log file
            with open("election_votes.txt", "w") as f:
                f.write("# Nepal PM Election Vote Log\n")
                f.write(f"# File created: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
                f.write("# " + "="*50 + "\n\n")
            
            print("\n  ✓ Election has been reset successfully!")
            time.sleep(2)
            return True
        else:
            print("\n  ✗ Reset cancelled.")
            time.sleep(1.5)
            return False

    def run(self):
        # Initialize vote log file
        with open("election_votes.txt", "a") as f:
            if os.path.getsize("election_votes.txt") == 0:
                f.write("# Nepal PM Election Vote Log\n")
                f.write(f"# File created: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
                f.write("# " + "="*50 + "\n\n")
        
        while True:
            self.clear_screen()
            print("\n" + "="*50)
            print("   NEPAL PM ELECTION - EVM SYSTEM")
            print("="*50)
            print("\n  MAIN MENU")
            print("  " + "-"*30)
            print("  1. 🗳️  Cast Vote")
            print("  2. 📊 View Results")
            print("  3. 📜 View Vote Log (from TXT file)")
            print("  4. 🔐 Admin Menu")
            print("  5. 🚪 Exit")
            print("  " + "-"*30)
            
            option = input("\n  Select option (1-5): ")
            
            if option == "1":
                self.cast_vote()
            elif option == "2":
                self.show_results()
            elif option == "3":
                self.view_vote_log()
            elif option == "4":
                pwd = input("\n  Admin password: ")
                if pwd == "admin123":
                    self.admin_menu()
                else:
                    print("\n  ✗ Invalid password!")
                    time.sleep(1)
            elif option == "5":
                self.clear_screen()
                print("\n" + "="*50)
                print("   EVM SHUTTING DOWN")
                print("   Thank you for using Nepal Election System")
                print("="*50)
                print("\n  ✨ Goodbye! ✨\n")
                break
            else:
                print("\n  ✗ Invalid option! Please select 1-5.")
                time.sleep(1)

    def admin_menu(self):
        while True:
            self.clear_screen()
            print("\n" + "="*50)
            print("   🔐 ADMIN MENU")
            print("="*50)
            print("\n  1. View Detailed Results")
            print("  2. Reset Entire Election")
            print("  3. Export Results to PDF (Simulated)")
            print("  4. Back to Main Menu")
            print("-"*50)
            
            choice = input("\n  Select option: ")
            
            if choice == "1":
                self.show_results()
            elif choice == "2":
                self.reset_election("admin123")
            elif choice == "3":
                print("\n  ℹ️  Results exported to 'election_results.txt'")
                self.export_results()
                time.sleep(2)
            elif choice == "4":
                break
            else:
                print("\n  ✗ Invalid option!")
                time.sleep(1)

    def export_results(self):
        """Export election results to a separate text file"""
        with open("election_results.txt", "w") as f:
            f.write("="*60 + "\n")
            f.write("NEPAL PRIME MINISTER ELECTION 2028 - RESULTS\n")
            f.write(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
            f.write("="*60 + "\n\n")
            f.write(f"Total Votes Cast: {self.total_voters}\n\n")
            f.write("-"*60 + "\n")
            f.write(f"{'Candidate Name':<35} {'Votes':<10} {'Percentage':<10}\n")
            f.write("-"*60 + "\n")
            
            for c_id, name in self.candidates.items():
                cnt = self.votes[c_id]
                percent = (cnt / self.total_voters * 100) if self.total_voters > 0 else 0
                f.write(f"{name:<35} {cnt:<10} {percent:.1f}%\n")
            
            f.write("-"*60 + "\n")
            
            # Determine winner
            if self.total_voters > 0:
                max_votes = max(self.votes.values())
                winners = [name for c_id, name in self.candidates.items() 
                          if self.votes[c_id] == max_votes and c_id != 7]
                
                if winners and max_votes > 0:
                    if len(winners) == 1:
                        f.write(f"\nWINNER: {winners[0]} with {max_votes} votes\n")
                    else:
                        f.write(f"\nTIE between: {', '.join(winners)} with {max_votes} votes each\n")
                else:
                    f.write("\nNOTA has the highest votes. Re-election recommended!\n")

if __name__ == "__main__":
    evm = EVMSimulator()
    evm.run()
