#the file ill use to create the dashboard
import login_page
import database

from PyQt6.QtWidgets import (QApplication, QWidget, QLabel,
                            QLineEdit, QPushButton, QVBoxLayout,
                            QHBoxLayout,QMessageBox, QFrame,
                            QToolButton)

from PyQt6.QtCore import Qt, QPoint, QSize, pyqtSignal
from PyQt6.QtGui import QPixmap, QMouseEvent, QIcon

class Dashboard(QWidget):
    def __init__(self, username):
        super().__init__()
        self.user = username
        self.setWindowTitle("Oort Horizon Secure Page")
        self.setGeometry(1000, 1000, 2000, 1000)#change loadingscreen size if change dashboard size
        #self.user_id = user_id
        self.setup_ui()


    def setup_ui(self):
        layout = QVBoxLayout()
    
        title = QLabel(f"Welcome to Oort Horizon, {self.user}")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        title.setStyleSheet("font-size: 20; font-weight: bold;")
        layout.addWidget(title)

        self.search = QLineEdit()
        self.search.setPlaceholderText("Search...")
        self.search.setFixedWidth(500)
        layout.addWidget(self.search, alignment=Qt.AlignmentFlag.AlignCenter)

        self.canvas = QWidget()
        self.canvas.setStyleSheet("background-color: 1e1e1e;")
        self.canvas.setFixedHeight(900)
        #self.canvas.setLayout(QVBoxLayout())
        layout.addWidget(self.canvas)

        self.setLayout(layout)   


        self.files = [("proj_OortCloud/file_image.png",'File'),
                 ("proj_OortCloud/file_image.png",'File'),
                 ("proj_OortCloud/file_image.png",'File')]
    
        self.icons = []

        for i, (file ,name) in enumerate(self.files):
            file_db_name = database.get_name(file)
            default_name = 'File'
    
            if file_db_name:
                name = file_db_name
            else:
                name = default_name

            icon = Icons(file, name, parent=self.canvas)
            icon.file_id = file[i]
            icon.show()
            self.icons.append(icon)
    
            coords = database.get_coords(icon.file_id)
            
            if coords:
                x,y = coords
                icon.move(QPoint(x,y))
            else:
                icon.move(50,50)

    
    def mousePressEvent(self, event):
        if event.button() == Qt.MouseButton.RightButton:
            self.bg_click = background_click(self)
            self.bg_click.move(event.globalPosition().toPoint())
            self.bg_click.show()

        super().mousePressEvent(event)  

    def open_file_create(self):
        self.file_create = background_click()
        self.file_create.show()

class Icons(QToolButton):
    doubleClicked = pyqtSignal()
    def __init__(self, image_path, text='', parent=None, file_id=None):
        super().__init__(parent)
        self.file_id = file_id

        self.pix = QPixmap(image_path)
        
        if self.pix.isNull():
            print("Failed to load image", image_path)

        self.setStyleSheet("""
            QButtonTool{
                qproperty-iconSize: 40px 40px;
                
                padding-bottom: 10px;
            }
        """)
        self.setIcon(QIcon(self.pix))
        self.setIconSize(QSize(50,50))
        self.setText(text)
        self.setToolButtonStyle(Qt.ToolButtonStyle.ToolButtonTextUnderIcon)
        self.setFixedSize(70,70)

        self.doubleClicked.connect(self.double_click)
        
        self.drag_offset = QPoint()

    def mousePressEvent(self, event):
        if event.button() == Qt.MouseButton.LeftButton:
            self.drag_offset = event.globalPosition().toPoint() - self.pos()

        elif event.button() == Qt.MouseButton.RightButton:
            #print("right button")
            self.right_click(event)

    def mouseMoveEvent(self, event):
        new_pos = event.globalPosition().toPoint() - self.drag_offset

        parent = self.parentWidget()
        rect = parent.contentsRect()

        min_x = rect.left()
        min_y = rect.top()

        max_x = int(min_x + rect.width() - self.width())
        max_y = int(min_y + rect.height() - self.height())

        clamped_x = max(min_x, min(new_pos.x(), max_x))
        clamped_y = max(min_y, min(new_pos.y(), max_y))
        #used for file position
        self.clamped_pos = QPoint(clamped_x, clamped_y)
        #-------
        #used for the right click
        self.shifted = QPoint(clamped_x + 50, clamped_y)
        #-------
        #print("clamped:", self.clamped_pos)
        if event.buttons() & Qt.MouseButton.LeftButton:
            return self.move(self.clamped_pos)
        
    def mouseReleaseEvent(self, event):
        x = self.clamped_pos.x()
        y = self.clamped_pos.y()
        database.save_coords(self.file_id, x,y)
        self.drag_offset = QPoint()
    
    def mouseDoubleClickEvent(self, event):
        if event.button() == Qt.MouseButton.LeftButton:
            self.doubleClicked.emit()

        super().mouseDoubleClickEvent(event)   
    
    def double_click(self):
        print('double clicked!')
        self.prompt = Dclick()
        self.prompt.show()
    
    def right_click(self,event):
        #print("shifted:", shifted)
        self.mouseMoveEvent(event)
        self.prompt = Rclick(self.shifted,current=self.text(),callback=self.apply_rename)
        self.prompt.show()

    def apply_rename(self, new_name):
        database.save_name(self.file_id, new_name)
        self.setText(new_name)
    

class Rclick(QWidget):
    def __init__(self, pos, current, callback):
        super().__init__()
        self.setFixedSize(200,500)
        self.callback = callback
        self.current = current
        self.move(pos)

        self.setup_ui()
       #self.show()

        self.setWindowFlag(Qt.WindowType.Popup |
        Qt.WindowType.FramelessWindowHint)
    
    def setup_ui(self):
        layout = QVBoxLayout()

        self.rename = QPushButton('Rename')
        self.delete = QPushButton('Delete')
        self.open = QPushButton('Open')

        self.open.clicked.connect(self.open_file)
        self.rename.clicked.connect(self.show_line_edit)
        self.delete.clicked.connect(self.delete_file)
        
        self.rename_edit = QLineEdit()
        self.rename_edit.setText(self.current)
        self.rename_edit.setPlaceholderText(self.current)
        self.rename_edit.hide()
        self.rename_edit.returnPressed.connect(self.name_file)

        self.setStyleSheet("""
        QPushButton{
            border-radius: 0px;
            background: transparent;
            font-size: 13px;
            padding: 5px;                   
            }
        QPushButton:hover{
            background-color: #4287f5;
            font-weight: bold;   
            }
        """)

        layout.addWidget(self.open)
        layout.addWidget(self.delete)
        layout.addWidget(self.rename)
        layout.addWidget(self.rename_edit)

        layout.setContentsMargins(0,0,0,20)
        layout.addStretch(7)
        layout.setSpacing(0)


        self.setLayout(layout)
    
    def show_line_edit(self):
        self.rename_edit.show()
        self.rename_edit.setFocus()
    
    def open_file(self):
        self.file_open = Dclick()
        self.file_open.show()
    
    def name_file(self):
        #WORK ON RENAME FUNCTION!!!!!!
        #connect the rename button to this function to rename file
        new_name = self.rename_edit.text()
        if new_name:
            self.callback(new_name)
        self.close()
    
    def delete_file(self):
        pass
        
        
class Dclick(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle('TEMP_FILE_NAME')
        self.setGeometry(1000,800,1000,800)
        self.move(800,400)
        self.setup_ui()
    
    def setup_ui(self):
        layout = QVBoxLayout()
        self.setLayout(layout)
 

class background_click(QWidget):
    def __init__(self, user_id, dashboard):
        super().__init__()
        self.user_id = user_id
        self.dashboard = dashboard
        self.setFixedSize(200,500)
        self.setup_ui()
        #self.show()

        self.setWindowFlag(Qt.WindowType.Popup |
        Qt.WindowType.FramelessWindowHint)
    
    def setup_ui(self):
        layout = QVBoxLayout()

        self.make_file = QPushButton('Create Folder')
        # self.make_file.clicked.connect(self.file_create)
        layout.addWidget(self.make_file)

        self.setLayout(layout)
    
    # def file_create(self):
    #     database.create_file(self.user_id, "proj_OortCloud/file_image.png") 
    #     self.dashboard.setup_ui()        