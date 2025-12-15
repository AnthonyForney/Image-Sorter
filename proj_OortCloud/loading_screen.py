import sys
import os
import dashboard
import login_page
import random

from PyQt6.QtWidgets import (QWidget, QLabel,QVBoxLayout, QProgressBar,
                            QGraphicsOpacityEffect)

from PyQt6.QtCore import Qt, QTimer, QPropertyAnimation
from PyQt6.QtGui import QFont, QFontDatabase



class LoadingScreen(QWidget):
    def __init__(self, username):
        super().__init__()
        self.user = username
        self.setWindowTitle("Oort Systems Secure Page")
        self.setGeometry(1000, 1000, 2000, 1000)
        self.font_path = os.path.join(os.path.dirname(__file__), "fonts", "Quadaptor.otf")
        self.font_id = QFontDatabase.addApplicationFont(self.font_path)
        self.families = QFontDatabase.applicationFontFamilies(self.font_id)
        self.progress_val = 0
        self.setup_ui()
        

        self.timer = QTimer()
        self.timer.timeout.connect(self.update_progress)
        self.timer.start(50)#updates 50ms

        self.word_list = ["Booting up system...",
             "Dusting off records...",
             "Compiling programs...",
             "Creating the perfect system...",
             "loading..."
             "Filing records...",
             "Checking information...",
             "Creating experience...",
             "Performing integrity check...",
             "Connecting to Oort Systems...",
             "Synchronizing data clusters...",
             "Preventing A.I. take over...",
             "Loading assets...",
             "Initializing components...",
             "Checking for updates...",
             "Preparing user interface...",
             "Creating environment...",
             "Verifying user integrity...",
             "Where is the memory...",
             "Entering system...",
             "Downloading system...",
             "Foreign system detected...",
             "Fetching requests...",
             "Memory leaking...",
             "Running REMNANT.exe",
             "[NULL]",
             f"{self.user} {self.user} {self.user}",
             "Decrypting text...",
             "Connecting to Oort Horizon database...",
             "The system does not recognize you...",
             "Searching: user/password_admin/",
             "Executing 'HOME.bin'",
             ]

        self.phrase_timer = QTimer()
        self.phrase_timer.timeout.connect(self.update_phrase)
        self.phrase_timer.start(100)
        
    def setup_ui(self):
        layout = QVBoxLayout()

        layout.addStretch(2)

        title = QLabel("Oort Horizon")
        custom_font = QFont(self.families, 50)
        custom_font.setBold(True)
        #custom_font.setItalic(True)

        
        title.setFont(custom_font)
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        title.setStyleSheet("""
        font-size: 100px;
        color: #46bdbd;
        font-weight: bold;
        """)
        layout.addWidget(title)
        if self.user == 'AntFy7':
            subtitle = QLabel("The horizon is not the end. it’s the threshold.")
            # subtitle.setStyleSheet("""
            #     font-size: 20px;
            #     color: red;
            #     font-weight: bold;
            # """)
        else:
            subtitle = QLabel("———Pioneers of the Digital Future———")

        subtitle.setStyleSheet("""
            font-size: 20px;
            color: #46bdbd;
            font-weight: bold;
        """)

        custom_font2 = custom_font
        custom_font2.setItalic(True)
        subtitle.setFont(custom_font2)
        subtitle.setAlignment(Qt.AlignmentFlag.AlignCenter)

        layout.addWidget(subtitle)
        layout.addStretch(1)
        
        self.status = QLabel("Starting up...")
        self.status.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.status.setStyleSheet("font-size: 20; font-weight: bold;")
        self.opacity_effect = QGraphicsOpacityEffect()
        self.status.setGraphicsEffect(self.opacity_effect)
        layout.addWidget(self.status)

        self.progress_bar = QProgressBar()
        self.progress_bar.setRange(0,1000)
        self.progress_bar.setValue(0)
        self.progress_bar.setFixedWidth(200)
        #self.progress_bar.setFixedHeight()
        self.progress_bar.setTextVisible(False)
        self.progress_bar.setStyleSheet("""
            QProgressBar {
                border: 2px transparent #46bdbd;
                background-color: #ffffff;
                border-radius: 0px;
                text-align: center;
                color: #ffffff;         
                margin-bottom: 450px;
            }
            
            QProgressBar::chunk{
                background-color: #46bdbd;
                border-radius: 0px;
            }
        """)
        layout.addWidget(self.progress_bar,alignment=Qt.AlignmentFlag.AlignCenter)

        self.setLayout(layout)

    def update_progress(self):
        if self.progress_val >= 900:
            self.progress_val += random.randint(0,1)
        
        else:
            self.progress_val += random.randint(1,10)

        self.progress_bar.setValue(self.progress_val)

        if self.progress_val >= 1000:
            self.timer.stop()
            self.open_dash()

    def update_phrase(self):
        phrase = random.choice(self.word_list)
        self.text_effect(phrase)

        self.phrase_timer.start(random.randint(3000, 6000))


    def text_effect(self, new_text):
        if random.random() < 0.2:
            glitch_chars = "▓▒█░■ØÆ"
            new_text = ''.join(
                ch if random.random() > 0.1 else random.choice(glitch_chars)
                for ch in new_text
            )

        self.fade_out = QPropertyAnimation(self.opacity_effect, b"opacity")
        self.fade_out.setDuration(150)
        self.fade_out.setStartValue(1)
        self.fade_out.setEndValue(0)

        self.fade_in = QPropertyAnimation(self.opacity_effect, b"opacity")
        self.fade_in.setDuration(150)
        self.fade_in.setStartValue(0)
        self.fade_in.setEndValue(1)

        def switch_text():
            self.status.setText(new_text)

        self.fade_out.finished.connect(switch_text)
        self.fade_out.finished.connect(self.fade_in.start)
        self.fade_out.start()
    
    def open_dash(self):
        #self.timer.stop()
        #self.status.stop()
        self.dashboard = dashboard.Dashboard(self.user)
        self.dashboard.show()
        self.close()
        

#make it so the loading text actually changes the bar changes and not be independent