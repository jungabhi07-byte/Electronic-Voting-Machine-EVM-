import os
from datetime import datetime

class Election:
    def __init__(self):
        self.candidates = {
            1: {"name": "Rabi Lamichhane", "party": "Rastriya Swatantra Party", "flag": "🟦"},
            2: {"name": "Sher Bahadur Deuba", "party": "Nepali Congress", "flag": "🟫"},
            3: {"name": "Puspa Kamal Dahal", "party": "Maoist Centre", "flag": "🔴"},
            4: {"name": "Khadga Prasad Oli", "party": "CPN-UML", "flag": "🟥"},
            5: {"name": "Madhav Kumar Nepal", "party": "CPN-Unified Socialist", "flag": "🟨"},
            6: {"name": "Upendra Yadav", "party": "Janata Samajbadi Party", "flag": "🟧"},
            7: {"name": "NOTA", "party": "None of The Above", "flag": "⚪"}
        }
        self.votes = {c_id: 0 for c_id in self.candidates}
        self.total_voters = 0
        self.vote_log = []

    def cast_vote(self, candidate_id, voter_id):
        voter_id = str(voter_id).strip()
        if not voter_id:
            return False, "Voter ID is required."
        if candidate_id not in self.candidates:
            return False, "Invalid candidate number."

        self.votes[candidate_id] += 1
        self.total_voters += 1
        candidate = self.candidates[candidate_id]
        vote_record = {
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "voter_id": voter_id,
            "candidate_id": candidate_id,
            "candidate_name": candidate["name"],
            "party": candidate["party"],
            "flag": candidate["flag"]
        }
        self.vote_log.append(vote_record)
        return True, vote_record

    def get_results(self):
        results = []
        for c_id, candidate in self.candidates.items():
            count = self.votes[c_id]
            percentage = (count / self.total_voters * 100) if self.total_voters > 0 else 0
            results.append({
                "id": c_id,
                "name": candidate["name"],
                "party": candidate["party"],
                "flag": candidate["flag"],
                "votes": count,
                "percentage": percentage
            })
        return results

    def get_winner_text(self):
        if self.total_voters == 0:
            return "No votes have been cast yet."

        max_votes = max(self.votes.values())
        winners = [self.candidates[c_id]["name"] for c_id in self.candidates
                   if self.votes[c_id] == max_votes and c_id != 7]

        if winners and max_votes > 0:
            if len(winners) == 1:
                return f"🏆 WINNER: {winners[0]} with {max_votes} votes"
            return f"🤝 TIE between: {', '.join(winners)} with {max_votes} votes each"

        return "📊 NOTA has the highest votes. Re-election recommended!"

    def reset(self):
        self.votes = {c_id: 0 for c_id in self.candidates}
        self.total_voters = 0
        self.vote_log = []

    def ensure_vote_file(self, path):
        # Get the directory from the path
        directory = os.path.dirname(path)
        if directory:  # Only create directory if path has a directory component
            os.makedirs(directory, exist_ok=True)
        if not os.path.exists(path) or os.path.getsize(path) == 0:
            with open(path, "w") as f:
                f.write("# Nepal PM Election Vote Log\n")
                f.write(f"# File created: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
                f.write("# " + "="*50 + "\n\n")

    def save_vote_record(self, vote_record, path):
        self.ensure_vote_file(path)
        with open(path, "a") as f:
            f.write(f"[{vote_record['timestamp']}] ")
            f.write(f"Voter ID: {vote_record['voter_id']} | ")
            f.write(f"Candidate #{vote_record['candidate_id']}: ")
            # FIXED: Changed \\n to \n (removed the extra backslash)
            f.write(f"{vote_record['flag']} {vote_record['candidate_name']} ({vote_record['party']})\n")

    def load_vote_log(self, path):
        try:
            with open(path, "r") as f:
                return f.read().strip()
        except FileNotFoundError:
            return "No vote log file found. No votes have been cast yet."

    def export_results(self, path):
        self.ensure_vote_file(path)
        with open(path, "w") as f:
            f.write("="*70 + "\n")
            f.write("NEPAL PRIME MINISTER ELECTION 2028 - RESULTS\n")
            f.write(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
            f.write("="*70 + "\n\n")
            f.write(f"Total Votes Cast: {self.total_voters}\n\n")
            f.write("-"*70 + "\n")
            f.write(f"{'Flag':<5} {'Candidate Name':<20} {'Party':<25} {'Votes':<8} {'Percentage':<10}\n")
            f.write("-"*70 + "\n")
            for result in self.get_results():
                f.write(f"{result['flag']:<5} {result['name']:<20} {result['party']:<25} {result['votes']:<8} {result['percentage']:.1f}%\n")
            f.write("-"*70 + "\n")
            f.write(self.get_winner_text() + "\n")

            