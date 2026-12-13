import sys
from PyQt6.QtWidgets import QApplication
from gui import Gui
from television import Television
from controller import Controller


# Create the application
app = QApplication(sys.argv)

# Create the GUI, television, and controller
window = Gui()
television = Television()
controller = Controller(window, television)

# Display the window
window.show()

sys.exit(app.exec())