#!/usr/bin/env python3
"""
Electronic Voting Machine (EVM) - PyQt5 GUI
Nepal Prime Minister Election 2028
"""

import sys
import os
from datetime import datetime
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QLabel, QPushButton, QLineEdit, QScrollArea, QMessageBox, QTextEdit
)
from PyQt5.QtCore import Qt, QSize
from PyQt5.QtGui import QFont, QColor
from evm_core import Election


class EVMApplication(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Nepal PM Election 2028 - Electronic Voting Machine")
        self.setGeometry(100, 100, 700, 800)
        
        # Initialize election backend
        self.election = Election()
        self.vote_file = os.path.join(os.path.expanduser("~"), ".evm_votes", "election_votes.txt")
        self.result_file = os.path.join(os.path.expanduser("~"), ".evm_votes", "election_results.txt")
        self.election.ensure_vote_file(self.vote_file)
        
        self.current_voter_id = None
        self.current_screen = None
        
        # Create central widget and layout
        self.central_widget = QWidget()
        self.setCentralWidget(self.central_widget)
        self.main_layout = QVBoxLayout()
        self.central_widget.setLayout(self.main_layout)
        
        self.show_main_menu()
    
    def clear_layout(self):
        """Clear all widgets from main layout"""
        while self.main_layout.count():
            child = self.main_layout.takeAt(0)
            if child.widget():
                child.widget().deleteLater()
    
    def show_main_menu(self):
        """Display main menu screen"""
        self.clear_layout()
        self.current_screen = "menu"
        
        # Title
        title = QLabel("Nepal PM Election 2028")
        title.setFont(QFont("Arial", 24, QFont.Bold))
        title.setAlignment(Qt.AlignCenter)
        self.main_layout.addWidget(title)
        
        subtitle = QLabel("Electronic Voting Machine")
        subtitle.setFont(QFont("Arial", 14))
        subtitle.setAlignment(Qt.AlignCenter)
        self.main_layout.addWidget(subtitle)
        
        # Buttons
        self.main_layout.addSpacing(30)
        
        btn_vote = QPushButton("1. Cast Your Vote")
        btn_vote.setFixedHeight(50)
        btn_vote.setFont(QFont("Arial", 12))
        btn_vote.clicked.connect(self.show_voter_id_screen)
        self.main_layout.addWidget(btn_vote)
        
        btn_results = QPushButton("2. View Results")
        btn_results.setFixedHeight(50)
        btn_results.setFont(QFont("Arial", 12))
        btn_results.clicked.connect(self.show_results_screen)
        self.main_layout.addWidget(btn_results)
        
        btn_exit = QPushButton("3. Exit App")
        btn_exit.setFixedHeight(50)
        btn_exit.setFont(QFont("Arial", 12))
        btn_exit.clicked.connect(self.close)
        self.main_layout.addWidget(btn_exit)
        
        self.main_layout.addStretch()
    
    def show_voter_id_screen(self):
        """Display voter ID entry screen"""
        self.clear_layout()
        self.current_screen = "voter_id"
        
        # Title
        title = QLabel("Nepal PM Election 2028")
        title.setFont(QFont("Arial", 18, QFont.Bold))
        title.setAlignment(Qt.AlignCenter)
        self.main_layout.addWidget(title)
        
        subtitle = QLabel("Enter Your Voter ID")
        subtitle.setFont(QFont("Arial", 16, QFont.Bold))
        subtitle.setAlignment(Qt.AlignCenter)
        self.main_layout.addWidget(subtitle)
        
        self.main_layout.addSpacing(20)
        
        # Input
        label = QLabel("Voter ID:")
        label.setFont(QFont("Arial", 12))
        self.main_layout.addWidget(label)
        
        self.voter_id_input = QLineEdit()
        self.voter_id_input.setFont(QFont("Arial", 12))
        self.voter_id_input.setFixedHeight(40)
        self.voter_id_input.setPlaceholderText("Enter your Voter ID")
        self.voter_id_input.returnPressed.connect(self.proceed_to_voting)
        self.main_layout.addWidget(self.voter_id_input)
        
        self.main_layout.addSpacing(20)
        
        # Buttons
        btn_proceed = QPushButton("Proceed to Voting")
        btn_proceed.setFixedHeight(50)
        btn_proceed.setFont(QFont("Arial", 12))
        btn_proceed.clicked.connect(self.proceed_to_voting)
        self.main_layout.addWidget(btn_proceed)
        
        btn_back = QPushButton("Back to Menu")
        btn_back.setFixedHeight(50)
        btn_back.setFont(QFont("Arial", 12))
        btn_back.clicked.connect(self.show_main_menu)
        self.main_layout.addWidget(btn_back)
        
        self.main_layout.addStretch()
        self.voter_id_input.setFocus()
    
    def proceed_to_voting(self):
        """Validate and proceed to voting screen"""
        voter_id = self.voter_id_input.text().strip()
        if not voter_id:
            QMessageBox.critical(self, "Error", "Please enter your Voter ID")
            return
        
        self.current_voter_id = voter_id
        self.show_vote_screen()
    
    def show_vote_screen(self):
        """Display candidate selection screen"""
        self.clear_layout()
        self.current_screen = "vote"
        
        # Voter ID display
        voter_label = QLabel(f"Voter ID: {self.current_voter_id}")
        voter_label.setFont(QFont("Arial", 12, QFont.Bold))
        voter_label.setStyleSheet("background-color: lightblue; padding: 10px; border-radius: 5px;")
        voter_label.setAlignment(Qt.AlignCenter)
        self.main_layout.addWidget(voter_label)
        
        # Title
        title = QLabel("Select Your Candidate:")
        title.setFont(QFont("Arial", 14, QFont.Bold))
        title.setAlignment(Qt.AlignCenter)
        self.main_layout.addWidget(title)
        
        # Scrollable candidates area
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll_widget = QWidget()
        scroll_layout = QVBoxLayout()
        scroll_widget.setLayout(scroll_layout)
        
        for cid, candidate in self.election.candidates.items():
            btn = QPushButton(
                f"{cid}. {candidate['flag']} {candidate['name']}\n{candidate['party']}"
            )
            btn.setFixedHeight(60)
            btn.setFont(QFont("Arial", 11))
            btn.clicked.connect(lambda checked, c=cid: self.cast_vote(c))
            scroll_layout.addWidget(btn)
        
        scroll_layout.addStretch()
        scroll.setWidget(scroll_widget)
        self.main_layout.addWidget(scroll)
        
        # Bottom buttons
        button_layout = QHBoxLayout()
        
        btn_finish = QPushButton("Finish Voting")
        btn_finish.setFixedHeight(50)
        btn_finish.setFont(QFont("Arial", 11))
        btn_finish.clicked.connect(self.finish_voting)
        button_layout.addWidget(btn_finish)
        
        btn_back = QPushButton("Back to Menu")
        btn_back.setFixedHeight(50)
        btn_back.setFont(QFont("Arial", 11))
        btn_back.clicked.connect(self.goto_menu)
        button_layout.addWidget(btn_back)
        
        self.main_layout.addLayout(button_layout)
    
    def cast_vote(self, candidate_id):
        """Record a vote"""
        if not self.current_voter_id:
            QMessageBox.critical(self, "Error", "Voter ID not set")
            return
        
        success, payload = self.election.cast_vote(candidate_id, self.current_voter_id)
        if success:
            self.election.save_vote_record(payload, self.vote_file)
            candidate_info = f"{payload['flag']} {payload['candidate_name']}\n({payload['party']})"
            QMessageBox.information(
                self,
                "Vote Recorded",
                f"Successfully voted for:\n{candidate_info}\n\nVoter ID: {self.current_voter_id}"
            )
        else:
            QMessageBox.critical(self, "Error", payload)
    
    def finish_voting(self):
        """Complete voting and return to menu"""
        self.current_voter_id = None
        QMessageBox.information(
            self,
            "Thank You",
            "Your vote has been recorded.\nThank you for voting!"
        )
        self.show_main_menu()
    
    def goto_menu(self):
        """Return to main menu"""
        self.current_voter_id = None
        self.show_main_menu()
    
    def show_results_screen(self):
        """Display election results"""
        self.clear_layout()
        self.current_screen = "results"
        
        # Title
        title = QLabel("Election Results")
        title.setFont(QFont("Arial", 16, QFont.Bold))
        title.setAlignment(Qt.AlignCenter)
        self.main_layout.addWidget(title)
        
        # Results display
        results_text = QTextEdit()
        results_text.setReadOnly(True)
        results_text.setFont(QFont("Courier", 10))
        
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
        
        results_text.setText(results_output)
        self.main_layout.addWidget(results_text)
        
        # Buttons
        button_layout = QHBoxLayout()
        
        btn_refresh = QPushButton("Refresh")
        btn_refresh.setFixedHeight(50)
        btn_refresh.setFont(QFont("Arial", 11))
        btn_refresh.clicked.connect(self.show_results_screen)
        button_layout.addWidget(btn_refresh)
        
        btn_export = QPushButton("Export Results")
        btn_export.setFixedHeight(50)
        btn_export.setFont(QFont("Arial", 11))
        btn_export.clicked.connect(self.export_results)
        button_layout.addWidget(btn_export)
        
        btn_back = QPushButton("Back to Menu")
        btn_back.setFixedHeight(50)
        btn_back.setFont(QFont("Arial", 11))
        btn_back.clicked.connect(self.show_main_menu)
        button_layout.addWidget(btn_back)
        
        self.main_layout.addLayout(button_layout)
    
    def export_results(self):
        """Export results to file"""
        self.election.export_results(self.result_file)
        QMessageBox.information(
            self,
            "Success",
            f"Results exported to\n{self.result_file}"
        )


def main():
    app = QApplication(sys.argv)
    window = EVMApplication()
    window.show()
    sys.exit(app.exec_())


if __name__ == "__main__":
    main()
