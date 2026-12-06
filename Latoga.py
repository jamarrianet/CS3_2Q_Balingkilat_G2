#Dianne Latoga 9-Balingkilat 
class Playlist:
    def __init__(self, name="My Playlist"):
        self.name = name
        self.songs = []

    def add(self, song):
        self.songs.append(song)

    def getByTitle(self, title):
        for song in self.songs:
            if song.title.lower() == title.lower():
                return song
        return None
        #this js returns a single song so ye

    def getAll(self):
        return self.songs

    def removeByTitle(self, title):
        target = self.getByTitle(title)
        if target is not None:
            self.songs.remove(target)
            return True
        return False

    def count(self):
        return len(self.songs)
    
    def getByArtist(self, artist):
        return [song for song in self.songs if song.artist.lower() == artist.lower()]
        #this returns a list so youll need a for loop to print

    def clear(self):
        self.songs.clear()
