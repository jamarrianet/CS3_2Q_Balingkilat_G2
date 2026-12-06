#30 SORIANO 
9 bk

class Song:
    def __init__(self, title, album, artist, duration, language):
        self.title = title
        self.album = album
        self.artist = artist
        self.duration = duration
        self.language = language
    def __str__(self):
        return f"{self.title} by {self.artist} | Album : {self.album}"
