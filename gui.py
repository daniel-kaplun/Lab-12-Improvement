from PyQt6.QtWidgets import (
    QWidget, QLabel, QLineEdit, QPushButton,
    QGridLayout, QHBoxLayout, QVBoxLayout, QProgressBar
)
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QPixmap, QIntValidator


class Gui(QWidget):
    """Creates the graphical interface for the television remote."""

    def __init__(self) -> None:
        """Initialize the television remote interface."""
        super().__init__()

        self.volume_label = QLabel("VOL")
        self.channel_label = QLabel("CH")

        self.vol_up_button = QPushButton("+")
        self.vol_down_button = QPushButton("-")

        self.channel_up_button = QPushButton("+")
        self.channel_down_button = QPushButton("-")

        self.power_button = QPushButton("⏻")
        self.mute_button = QPushButton("🔇")

        self.status_button = QPushButton("STATUS")
        self.input_channel = QLineEdit()
        self.input_channel.setPlaceholderText("Enter Channel")
        self.input_channel.setValidator(QIntValidator(1, 99))
        self.submit_channel_input = QPushButton("Submit")

        title = QLabel("Television Remote")

        # Create channel buttons
        self.channel_buttons = []

        for i in range(10):
            button = QPushButton(str(i))
            self.channel_buttons.append(button)

        # Arrange the channel buttons in a grid
        channel_grid = QGridLayout()

        for i, button in enumerate(self.channel_buttons):
            if i == 9:
                channel_grid.addWidget(button, 3, 1)
            else:
                channel_grid.addWidget(button, i // 3, i % 3)

        # Create image display
        self.image_label = QLabel()
        self.image_label.setFixedSize(300, 200)
        self.image_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.image_label.setStyleSheet("background-color: black;")

        # Create the volume controls layout
        volume_layout = QVBoxLayout()
        volume_layout.addWidget(self.vol_up_button)
        volume_layout.addWidget(
            self.volume_label,
            alignment=Qt.AlignmentFlag.AlignCenter
        )
        volume_layout.addWidget(self.vol_down_button)

        # Create the channel controls layout
        channel_layout = QVBoxLayout()
        channel_layout.addWidget(self.channel_up_button)
        channel_layout.addWidget(
            self.channel_label,
            alignment=Qt.AlignmentFlag.AlignCenter
        )
        channel_layout.addWidget(self.channel_down_button)

        # Combine the volume and channel controls
        controls_layout = QHBoxLayout()
        controls_layout.addLayout(volume_layout)
        controls_layout.addLayout(channel_layout)

        # Create the volume progress bar
        self.volume_bar = QProgressBar()
        self.volume_bar.setRange(0, 10)
        self.volume_bar.setValue(0)
        self.volume_bar.setFormat("Volume: %v")

        # Create the main window layout
        main_layout = QVBoxLayout()

        main_layout.addWidget(
            title,
            alignment=Qt.AlignmentFlag.AlignCenter
        )

        main_layout.addWidget(
            self.power_button,
            alignment=Qt.AlignmentFlag.AlignLeft
        )

        main_layout.addLayout(controls_layout)

        main_layout.addWidget(
            self.mute_button,
            alignment=Qt.AlignmentFlag.AlignCenter
        )

        main_layout.addWidget(
            self.status_button,
            alignment=Qt.AlignmentFlag.AlignCenter
        )

        main_layout.addWidget(
            self.input_channel,
            alignment=Qt.AlignmentFlag.AlignCenter
        )

        main_layout.addWidget(
            self.submit_channel_input,
            alignment=Qt.AlignmentFlag.AlignCenter
        )

        main_layout.addLayout(channel_grid)

        main_layout.addWidget(
            self.image_label,
            alignment=Qt.AlignmentFlag.AlignCenter
        )

        main_layout.addWidget(
            self.volume_bar,
            alignment=Qt.AlignmentFlag.AlignCenter
        )

        self.setLayout(main_layout)

    def display_image(self, image_path: str) -> None:
        """Display the image for the currently selected channel."""
        try:
            pixmap = QPixmap(image_path)

            if pixmap.isNull():
                print("Unable to load channel image.")
                self.image_label.clear()
                return

            pixmap = pixmap.scaled(
                self.image_label.size(),
                Qt.AspectRatioMode.KeepAspectRatio,
                Qt.TransformationMode.SmoothTransformation
            )

            self.image_label.setPixmap(pixmap)

        except (OSError, RuntimeError) as error:
            print(f"Error loading image: {error}")
            self.image_label.clear()