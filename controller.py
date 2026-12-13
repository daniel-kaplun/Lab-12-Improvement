from gui import Gui
from television import Television


class Controller:
    """Connects the television remote interface to the television."""

    def __init__(self, gui: Gui, television: Television) -> None:
        """Initialize the controller and connect the GUI buttons."""
        self.gui = gui
        self.television = television

        # Connect the power and mute buttons
        self.gui.power_button.clicked.connect(self.power)
        self.gui.mute_button.clicked.connect(self.mute)

        # Connect the volume buttons
        self.gui.vol_up_button.clicked.connect(self.volume_up)
        self.gui.vol_down_button.clicked.connect(self.volume_down)

        # Connect the channel buttons
        self.gui.channel_up_button.clicked.connect(self.channel_up)
        self.gui.channel_down_button.clicked.connect(self.channel_down)

        # Connect the status and channel input buttons
        self.gui.status_button.clicked.connect(self.status)
        self.gui.submit_channel_input.clicked.connect(self.set_channel)

        # Connect each numeric button to the channel input
        for button in self.gui.channel_buttons:
            button.clicked.connect(
                lambda checked=False, b=button: self.input_channel(b.text())
            )

    def power(self) -> None:
        """Toggle the television power and update the channel image."""
        self.television.power()

        if self.television.is_powered_on():
            self.set_channel_picture()
        else:
            self.gui.image_label.clear()

        print("Power button clicked.")

    def update_volume_bar(self) -> None:
        """Update the progress bar to show the current volume."""
        volume = self.television.get_volume()
        self.gui.volume_bar.setValue(volume)

    def mute(self) -> None:
        """Mute or unmute the television and update the volume bar."""
        self.television.mute()

        if self.television.is_powered_on():
            print("Mute button clicked.")
            self.update_volume_bar()
        else:
            print("Television is off. Cannot mute.")

    def volume_up(self) -> None:
        """Increase the volume and report the result."""
        volume_before = self.television.get_volume()
        self.television.volume_up()

        if self.television.is_powered_on():
            volume = self.television.get_volume()

            if volume_before < volume:
                print(f"Volume increased to {volume}.")
                self.update_volume_bar()
            else:
                print(f"Volume is already at maximum ({volume}).")
        else:
            print("Television is off. Cannot change volume.")

    def volume_down(self) -> None:
        """Decrease volume and report result."""
        volume_before = self.television.get_volume()
        self.television.volume_down()

        if self.television.is_powered_on():
            volume = self.television.get_volume()

            if volume_before > volume or (volume_before == 0 and volume > 0):
                print(f"Volume decreased to {volume}.")
                self.update_volume_bar()
            else:
                print(f"Volume is already at minimum ({volume}).")
        else:
            print("Television is off. Cannot change volume.")

    def set_channel_picture(self) -> None:
        """Display the image connected with current channel."""
        image_path = self.television.get_channel_picture()

        if image_path:
            self.gui.display_image(image_path)
        else:
            self.gui.image_label.clear()

    def channel_up(self) -> None:
        """Increase the channel and update the displayed image."""
        channel_before = self.television.get_channel()
        self.television.channel_up()

        if self.television.is_powered_on():
            channel = self.television.get_channel()

            if channel_before < channel:
                print(f"Channel switched up to {channel}.")
            else:
                print(f"Last channel already selected. Wrapped to {channel}.")

            self.set_channel_picture()
        else:
            print("Television is off. Cannot change channel.")

    def channel_down(self) -> None:
        """Decrease the channel and update the displayed image."""
        channel_before = self.television.get_channel()
        self.television.channel_down()

        if self.television.is_powered_on():
            channel = self.television.get_channel()

            if channel_before > channel:
                print(f"Channel switched down to {channel}.")
            else:
                print(f"First channel already selected. Wrapped to {channel}.")

            self.set_channel_picture()
        else:
            print("Television is off. Cannot change channel.")

    def set_channel(self) -> None:
        """Validate the entered channel and change the television channel."""
        try:
            channel = int(self.gui.input_channel.text())

            if self.television.set_channel(channel):
                print(f"Channel successfully changed to {channel}.")
                self.set_channel_picture()
            else:
                print("Invalid channel or television is off.")

        except ValueError:
            print("Please enter a valid whole number.")

        finally:
            self.gui.input_channel.clear()

    def status(self) -> None:
        """Print the current television status."""
        print(self.television)

    def input_channel(self, digit: str) -> None:
        """Input number into channel field."""
        self.gui.input_channel.setText(
            self.gui.input_channel.text() + digit
        )    
    