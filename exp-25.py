Python 3.7.0 (v3.7.0:1bf9cc5093, Jun 27 2018, 04:06:47) [MSC v.1914 32 bit (Intel)] on win32
Type "copyright", "credits" or "license()" for more information.
>>> class Time:
    def __init__(self, seconds):
        self.seconds = seconds

    def convert_to_minutes(self):
        minutes = self.seconds // 60
        seconds = self.seconds % 60
        return f"{minutes}:{seconds:02d}"

    def convert_to_hours(self):
        hours = self.seconds // 3600
        remaining = self.seconds % 3600
        minutes = remaining // 60
        seconds = remaining % 60
        return f"{hours}:{minutes:02d}:{seconds:02d}"
