import os

# Configure Kivy for macOS
os.environ['KIVY_WINDOW'] = 'sdl2'

from kivy.config import Config
Config.set('graphics', 'width', '500')
Config.set('graphics', 'height', '800')
Config.set('graphics', 'resizable', '1')
Config.set('kivy', 'exit_on_escape', '1')

from kivy.app import App
from kivy.lang import Builder
from kivy.uix.popup import Popup
from kivy.uix.label import Label
from kivy.uix.screenmanager import Screen, ScreenManager
from evm_core import Election

KV = """
ScreenManager:
    id: screen_manager
    MainMenu:
    VoterIDScreen:
    VoteScreen:
    ResultsScreen:

<MainMenu>:
    name: 'menu'
    BoxLayout:
        orientation: 'vertical'
        padding: 20
        spacing: 20

        Label:
            text: 'Nepal PM Election 2028'
            size_hint_y: None
            height: '60dp'
            font_size: '28sp'
            bold: True

        Label:
            text: 'Electronic Voting Machine'
            size_hint_y: None
            height: '40dp'
            font_size: '16sp'

        BoxLayout:
            orientation: 'vertical'
            spacing: 15
            
            Button:
                text: '1. Cast Your Vote'
                font_size: '18sp'
                on_release: app.goto_vote()

            Button:
                text: '2. View Results'
                font_size: '18sp'
                on_release: app.goto_results()

            Button:
                text: '3. Exit App'
                font_size: '18sp'
                on_release: app.stop()

<VoterIDScreen>:
    name: 'voter_id'
    BoxLayout:
        orientation: 'vertical'
        padding: 20
        spacing: 20

        Label:
            text: 'Nepal PM Election 2028'
            size_hint_y: None
            height: '60dp'
            font_size: '24sp'
            bold: True

        Label:
            text: 'Enter Your Voter ID'
            size_hint_y: None
            height: '40dp'
            font_size: '18sp'
            bold: True

        TextInput:
            id: voter_id_input
            hint_text: 'Enter your Voter ID'
            multiline: False
            size_hint_y: None
            height: '50dp'
            font_size: '16sp'

        Button:
            text: 'Proceed to Voting'
            size_hint_y: None
            height: '50dp'
            font_size: '16sp'
            on_release: app.start_voting()

        Button:
            text: 'Back to Menu'
            size_hint_y: None
            height: '50dp'
            on_release: app.goto_menu()

<VoteScreen>:
    name: 'vote'
    BoxLayout:
        orientation: 'vertical'
        padding: 16
        spacing: 12

        Label:
            id: voter_id_label
            text: 'Voter ID: [Loading]'
            size_hint_y: None
            height: '35dp'
            font_size: '14sp'
            bold: True

        Label:
            text: 'Select Your Candidate:'
            size_hint_y: None
            height: '30dp'
            font_size: '14sp'
            bold: True

        ScrollView:
            GridLayout:
                cols: 1
                spacing: 10
                size_hint_y: None
                height: self.minimum_height
                padding: 5

                Button:
                    text: '1. 🟦 Rabi Lamichhane\\nRastriya Swatantra Party'
                    on_release: app.cast_vote(1)
                    size_hint_y: None
                    height: '70dp'
                Button:
                    text: '2. 🟫 Sher Bahadur Deuba\\nNepali Congress'
                    on_release: app.cast_vote(2)
                    size_hint_y: None
                    height: '70dp'
                Button:
                    text: '3. 🔴 Puspa Kamal Dahal\\nMaoist Centre'
                    on_release: app.cast_vote(3)
                    size_hint_y: None
                    height: '70dp'
                Button:
                    text: '4. 🟥 Khadga Prasad Oli\\nCPN-UML'
                    on_release: app.cast_vote(4)
                    size_hint_y: None
                    height: '70dp'
                Button:
                    text: '5. 🟨 Madhav Kumar Nepal\\nCPN-Unified Socialist'
                    on_release: app.cast_vote(5)
                    size_hint_y: None
                    height: '70dp'
                Button:
                    text: '6. 🟧 Upendra Yadav\\nJanata Samajbadi Party'
                    on_release: app.cast_vote(6)
                    size_hint_y: None
                    height: '70dp'
                Button:
                    text: '7. ⚪ NOTA\\nNone of The Above'
                    on_release: app.cast_vote(7)
                    size_hint_y: None
                    height: '70dp'

        BoxLayout:
            size_hint_y: None
            height: '50dp'
            spacing: 10

            Button:
                text: 'Finish Voting'
                on_release: app.finish_voting()

            Button:
                text: 'Back to Menu'
                on_release: app.goto_menu()

<ResultsScreen>:
    name: 'results'
    BoxLayout:
        orientation: 'vertical'
        padding: 16
        spacing: 12

        Label:
            text: 'Election Results'
            size_hint_y: None
            height: '40dp'
            font_size: '20sp'
            bold: True

        ScrollView:
            GridLayout:
                id: results_container
                cols: 1
                size_hint_y: None
                height: self.minimum_height
                spacing: 8

        BoxLayout:
            size_hint_y: None
            height: '50dp'
            spacing: 10

            Button:
                text: 'Refresh'
                on_release: app.update_results_display()

            Button:
                text: 'Export Results'
                on_release: app.export_results()

            Button:
                text: 'Back to Menu'
                on_release: app.goto_menu()
"""

class MainMenu(Screen):
    pass

class VoterIDScreen(Screen):
    pass

class VoteScreen(Screen):
    def on_pre_enter(self):
        app = App.get_running_app()
        self.ids.voter_id_label.text = f'Voter ID: {app.current_voter_id}'

class ResultsScreen(Screen):
    def on_pre_enter(self):
        self.update_results()

    def update_results(self):
        self.ids.results_container.clear_widgets()
        app = App.get_running_app()
        election = app.election

        self.ids.results_container.add_widget(Label(text=f"Total Votes Cast: {election.total_voters}", size_hint_y=None, height='40dp'))
        self.ids.results_container.add_widget(Label(text='-'*50, size_hint_y=None, height='20dp'))
        
        for result in election.get_results():
            text = f"{result['flag']} {result['name']}\n{result['party']}\nVotes: {result['votes']} ({result['percentage']:.1f}%)"
            self.ids.results_container.add_widget(Label(text=text, size_hint_y=None, height='75dp'))
        
        self.ids.results_container.add_widget(Label(text='-'*50, size_hint_y=None, height='20dp'))
        self.ids.results_container.add_widget(Label(text=election.get_winner_text(), size_hint_y=None, height='50dp'))

class EVMMobileApp(App):
    def build(self):
        self.election = Election()
        self.vote_file = os.path.join(self.user_data_dir, 'election_votes.txt')
        self.result_file = os.path.join(self.user_data_dir, 'election_results.txt')
        self.election.ensure_vote_file(self.vote_file)
        self.current_voter_id = None
        return Builder.load_string(KV)

    def goto_menu(self):
        self.current_voter_id = None
        self.root.current = 'menu'

    def goto_vote(self):
        voter_id_screen = self.root.get_screen('voter_id')
        voter_id_screen.ids.voter_id_input.text = ''
        self.root.current = 'voter_id'

    def start_voting(self):
        voter_id_screen = self.root.get_screen('voter_id')
        voter_id = voter_id_screen.ids.voter_id_input.text.strip()
        
        if not voter_id:
            self.show_message('Error', 'Please enter your Voter ID')
            return
        
        self.current_voter_id = voter_id
        self.root.current = 'vote'

    def finish_voting(self):
        self.current_voter_id = None
        self.show_message('Thank You', 'Your vote has been recorded. Thank you for voting!')
        self.goto_menu()

    def goto_results(self):
        results_screen = self.root.get_screen('results')
        results_screen.update_results()
        self.root.current = 'results'

    def cast_vote(self, candidate_id):
        if not self.current_voter_id:
            self.show_message('Error', 'Voter ID not set. Please go back and enter your Voter ID.')
            return
        
        success, payload = self.election.cast_vote(candidate_id, self.current_voter_id)
        if success:
            self.election.save_vote_record(payload, self.vote_file)
            candidate_info = f"{payload['flag']} {payload['candidate_name']}\n({payload['party']})"
            self.show_message('Vote Recorded', f"Successfully voted for:\n{candidate_info}")
        else:
            self.show_message('Error', payload)

    def update_results_display(self):
        results_screen = self.root.get_screen('results')
        results_screen.update_results()

    def export_results(self):
        self.election.export_results(self.result_file)
        self.show_message('Success', f'Results exported to {self.result_file}')

    def show_message(self, title, message):
        popup = Popup(title=title,
                      content=Label(text=message),
                      size_hint=(0.8, 0.4))
        popup.open()

if __name__ == '__main__':
    EVMMobileApp().run()