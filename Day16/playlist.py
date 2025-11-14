class PlaylistIterator:
    def __init__(self, songs):
        self.songs = songs
        self.index = 0

    def __iter__(self):
        return self

    def __next__(self):
        if not self.songs:
            raise StopIteration("No songs in the playlist.")
        song = self.songs[self.index]
        self.index = (self.index + 1) % len(self.songs)  
        return f"Playing: {song}"

    def prev(self):
        if not self.songs:
            raise StopIteration("No songs in the playlist.")
        self.index = (self.index - 1) % len(self.songs)  
        return f"Playing: {self.songs[self.index]}"


playlist = ["Shape of You", "Believer", "Perfect", "Counting Stars"]
player = PlaylistIterator(playlist)

print(next(player))  
print(next(player))  
print(next(player))  
print(next(player))  
print(next(player))  
print(player.prev()) 