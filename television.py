
from pathlib import Path


class Television:
    """Represents a television with power, volume, channel, and mute controls."""

    MIN_VOLUME = 0
    MAX_VOLUME = 10
    MIN_CHANNEL = 1
    MAX_CHANNEL = 99

    def __init__(self) -> None:
        """Initialize the television with its default settings."""
        self.__status = False
        self.__muted = False
        self.__volume = Television.MIN_VOLUME
        self.__channel = Television.MIN_CHANNEL

    def power(self) -> None:
        """Turn the television on or off."""
        self.__status = not self.__status

    def mute(self) -> None:
        """Mute or unmute the television if it is powered on."""
        if self.__status:
            self.__muted = not self.__muted

    def channel_up(self) -> None:
        """Increase the channel, wrapping to the minimum when necessary."""
        if self.__status:
            if self.__channel < Television.MAX_CHANNEL:
                self.__channel += 1
            else:
                self.__channel = Television.MIN_CHANNEL

    def channel_down(self) -> None:
        """Decrease the channel, wrapping to the maximum when necessary."""
        if self.__status:
            if self.__channel > Television.MIN_CHANNEL:
                self.__channel -= 1
            else:
                self.__channel = Television.MAX_CHANNEL

    def volume_up(self) -> None:
        """Increase the volume and unmute the television if necessary."""
        if self.__status:
            self.__muted = False

            if self.__volume < Television.MAX_VOLUME:
                self.__volume += 1

    def volume_down(self) -> None:
        """Decrease the volume and unmute the television if necessary."""
        if self.__status:
            self.__muted = False

            if self.__volume > Television.MIN_VOLUME:
                self.__volume -= 1

    def get_status(self) -> bool:
        """Return whether the television is powered on."""
        return self.__status

    def get_channel(self) -> int:
        """Return the current channel."""
        return self.__channel

    def get_volume(self) -> int:
        """Return the current volume, or zero if the television is muted."""
        return Television.MIN_VOLUME if self.__muted else self.__volume

    def is_powered_on(self) -> bool:
        """Return whether the television is powered on."""
        return self.__status

    def set_channel(self, channel: int) -> bool:
        """Set the channel if the television is on and the channel is valid."""
        if (
            self.get_status()
            and Television.MIN_CHANNEL <= channel <= Television.MAX_CHANNEL
        ):
            self.__channel = channel
            return True

        return False

    # Store the paths for the first nine channel images
    image_folder = Path(__file__).resolve().parent / "Images"
    image_dictionary: dict[int, str] = {}

    for i in range(1, 10):
        image_dictionary[i] = str(image_folder / f"channel{i}.jpg")

    def get_channel_picture(self) -> str | None:
        """Return the image path for the current channel, if available."""
        channel = self.get_channel()

        image = (
            self.image_dictionary[channel]
            if channel in self.image_dictionary
            else None
        )

        return image

    def __str__(self) -> str:
        """Return the television's current power, channel, and volume status."""
        volume = (
            Television.MIN_VOLUME
            if self.__muted
            else self.__volume
        )

        return (
            f"Power = {self.__status}, "
            f"Channel = {self.__channel}, "
            f"Volume = {volume}"
        )
