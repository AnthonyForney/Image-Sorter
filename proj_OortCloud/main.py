import login_page
import dashboard
import loading_screen
import database

import sys
#import sqlite3
from PyQt6.QtWidgets import (QApplication)



if __name__ == '__main__':
    database.init_db() #database exists
    #login_page.delete_user("tester2")
    database.show_users()
    print()
    database.show_coords()
    print()
    database.show_names()
    print()
    #database.show_files()
    app = QApplication(sys.argv)
    #loading = loading_screen.LoadingScreen()
    #loading.show()
    dashboard = dashboard.Dashboard("joe")
    dashboard.show()
    window = login_page.Login_page()
    window.show()
    sys.exit(app.exec())


    #when you close dashboard everything must close