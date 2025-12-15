import os
import hashlib
import dashboard
import loading_screen
import database

from PyQt6.QtWidgets import (QApplication, QWidget, QLabel,
                            QLineEdit, QPushButton, QVBoxLayout,
                            QMessageBox)

from PyQt6.QtCore import Qt
from PyQt6.QtGui import QFont, QFontDatabase


class register(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Register")
        self.setGeometry(400, 300, 300, 300)
        self.font_path = os.path.join(os.path.dirname(__file__), "fonts", "Quadaptor.otf")
        self.font_id = QFontDatabase.addApplicationFont(self.font_path)
        self.families = QFontDatabase.applicationFontFamilies(self.font_id)
        self.setup_ui()

    def setup_ui(self):
        layout = QVBoxLayout()

        title = QLabel("Oort Horizon")
        custom_font = QFont(self.families)
        custom_font.setBold(True)
        title.setFont(custom_font)
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        title.setStyleSheet("""
        font-size: 40px;
        color: #46bdbd;
        font-weight: bold;
        margin-bottom: 0px;
        """)

        reg_label = QLabel("Create a Username and Password")
        reg_label.setAlignment(Qt.AlignmentFlag.AlignHCenter)
        reg_label.setStyleSheet("""
        font-size: 12px;
        font-weight: normal;
        margin-bottom: 17%;
        """)
        layout.addStretch(1)
        layout.addWidget(title)
        layout.addStretch(3)
        layout.addWidget(reg_label)
        

        self.set_username = QLineEdit()
        self.set_username.setPlaceholderText("Set Username")
        layout.addWidget(self.set_username)

        self.set_password = QLineEdit()
        self.set_password.setPlaceholderText("Set Password")
        self.set_password.setEchoMode(QLineEdit.EchoMode.Password)
        layout.addWidget(self.set_password)

        go_button = QPushButton("Go")
        go_button.clicked.connect(self.check_credentials)
        layout.addWidget(go_button)

        back_button = QPushButton("Return to login")
        back_button.setFixedWidth(100)
        back_button.clicked.connect(self.go_back)
        layout.addWidget(back_button, alignment=Qt.AlignmentFlag.AlignCenter)
        layout.addStretch()

        go_button.setStyleSheet("""
            QPushButton {
                background-color: #46bdbd;
                color: white;
                border-radius: 5px;
                padding: 5px;
            }
            QPushButton:hover{
                background-color: #50d9d9;
            }
        """)

        back_button.setStyleSheet("""
            QPushButton {
                font-size: 10px;
                background: transparent;
                color: white;
                border-radius: 5px;
                padding: 5px;
            }
            QPushButton:hover{
                text-decoration: underline;
            }
        """)

        self.setStyleSheet("""
        QWidget {
            background-color: #1e1e1e;
        }
        QLineEdit {
            border: 1px solid #ffffff;
            border-radius: 5px;
            padding: 5px;                   
        }
        """)
       
        self.setLayout(layout)
    
    def check_credentials(self):
        '''
        checks if username and password are valid to use
        '''
        username = self.set_username.text().strip()
        password = self.set_password.text().strip()
        special_chars =['!','@','#','$','%','^','&','*','(',')']
        #tof = False
        has_special = any(char in special_chars for char in password)

        if len(username.strip()) == 0 and len(password.strip()) == 0:
            self.show_message("Must enter a username and password")

        elif len(username.strip()) == 0:
            self.show_message("Username must be at least one character")
            
        elif len(password.strip()) <= 5:
            self.show_message("Password must be greater than five characters")
            

        elif not has_special:
            self.show_message("Password must have a special character")
        else: 
            if database.save_user(username, password):
                self.show_message("Registration successful!")
                self.open_login()
            else:
                self.show_message("Username already exists.")
            #tof = True
            #if tof is True:
                #self.open_login()
    
    def go_back(self):
        '''
        returns user to login page
        '''
        self.back = Login_page()
        self.back.show()
        self.close()

    def open_login(self):
        '''
        opens the login page
        '''
        self.login_screen_open = Login_page()
        self.login_screen_open.show()
        self.close()
    
    def show_message(self, message):
        msg = QMessageBox()
        msg.setText(message)
        msg.exec()
        
    
class Login_page(QWidget):
    def __init__(self,):
        super().__init__()
        self.setWindowTitle('Login Page')
        self.setGeometry(400, 300, 300, 300)
        self.font_path = os.path.join(os.path.dirname(__file__), "fonts", "Quadaptor.otf")
        self.font_id = QFontDatabase.addApplicationFont(self.font_path)
        self.families = QFontDatabase.applicationFontFamilies(self.font_id)
        self.setup_ui()

    def setup_ui(self):
        layout = QVBoxLayout()
        title = QLabel("Oort Horizon")
        custom_font = QFont(self.families, 50)
        custom_font.setBold(True)
        title.setFont(custom_font)
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        title.setStyleSheet("""
        font-size: 40px;
        color: #46bdbd;
        font-weight: bold;
        margin-bottom: -5px;
        """)

        subtitle = QLabel("Security Login")
        subtitle.setAlignment(Qt.AlignmentFlag.AlignCenter)
        subtitle.setStyleSheet("""
        QLabel{              
            font-size: 12px;
            font-weight: normal;
            border: 2px solid black
            margin-bottom: -40%;
        }
        """)

        layout.addWidget(title)
        layout.addWidget(subtitle)

        self.username = QLineEdit()
        self.username.setPlaceholderText("Username...")
        layout.addWidget(self.username)

        self.password = QLineEdit()
        self.password.setPlaceholderText("Password...")
        self.password.setEchoMode(QLineEdit.EchoMode.Password)
        layout.addWidget(self.password)

        login_button = QPushButton("login")
        login_button.clicked.connect(self.check_login)
        layout.addWidget(login_button)

        sign_up = QPushButton("register")
        sign_up.clicked.connect(self.open_register)
        layout.addWidget(sign_up)

        login_button.setStyleSheet("""
            QPushButton {
                background-color: #46bdbd;
                color: white;
                border-radius: 5px;
                padding: 5px;
            }
            QPushButton:hover{
                background-color: #50d9d9;
            }
        """)

        sign_up.setStyleSheet("""
        QPushButton {
            font-size: 10px;
            background: transparent;
            color: white;
            border-radius: 5px;
            padding: 5px;
        }
        QPushButton:hover{
            text-decoration: underline;
        }
        """)

        self.setStyleSheet("""
        QWidget {
            background-color: #1e1e1e;
        }
        QLineEdit {
            border: 1px solid #ffffff;
            border-radius: 5px;
            padding: 5px;                   
        }
        """)

        self.setLayout(layout)

    def open_register(self):
            #takes you to a different page to register
            self.register = register()
            self.register.show()
            self.close()

    def check_login(self):
        username = self.username.text()
        password = self.password.text()

        if database.check_user(username, password):
            self.open_loading()
            #self.open_dash()
        else:
             self.message_box("Invalid Credentials")
    
    def message_box(self, message):
        msg = QMessageBox()
        #msg.setWindowTitle(title)
        msg.setText(message)
        msg.exec()
    #commented out for testing

    def open_loading(self):
        self.loading_screen = loading_screen.LoadingScreen(self.username.text())
        self.loading_screen.show()
        self.close()
    '''    
    def open_dash(self):
        self.open_dashboard = dashboard.Dashboard(self.username.text())
        self.open_dashboard.show()
        self.close()
    '''