"""
Cugtas, Jairo Vincent M.
Latoga, Dianne R.
Soriano, Marriane Audrey F.
main.py
CS3 SA4
06/12/26
"""


from Latoga import Playlist #import main container class (playlist) and individual class (song).
from Soriano import Song

def main():
    playlist_name = input("Enter playlist name :) ") #code for custom playlist, falls to a default name if left empty.
    if not playlist_name:
        playlist_name = ("Playlist ko") 

    playlist = Playlist(playlist_name) #instantiates the playlist.
    
    while True: #loop & displays the options.
        print(f"\n--- {playlist.name} {playlist.count()} ---") #returns playlist name and number of songs.
        print("1. Add a song")
        print("2. Get a song by property")
        print("3. Get all songs")
        print("4. Remove a song by property")
        print("5. Count songs")
        print("0. Exit")
        
        choice = int(input("Choose an option (number, e.g.: 2): ")) #converts str to int so it can be used.

        if choice == 1:
            title = input("Title: ")
            album = input("Album: ")
            artist = input("Artist: ")
            duration = input("Duration: ")
            language = input("Language: ")

            song = Song(title, album, artist, duration, language) #must match the imported code in order.
            playlist.add(song)
            print(f"Added {song.title} to {playlist.name}.")

        elif choice == 2:
            title = input("Enter the song title to search: ")
            song = playlist.getByTitle(title)
            if song is not None:
                print(song)
            else:
                print("Song not found.")
                        
        elif choice == 3:
            if playlist.count() == 0:
                print("The playlist is empty.")
            else:
                for song in playlist.getAll():
                    print(song)

        elif choice == 4:
            title = input("Enter the title of the song to remove: ")
            if playlist.removeByTitle(title): #removebyTitle() returns True if found, False otherwise.
                print("Song removed.")
            else:
                print("Song not found.")

        elif choice == 5:
            print(f"Number of songs: {playlist.count()}")

        elif choice == 0:
            print("Adios!")
            break #breaks loop & closes the program

        else:
            print("\nInvalid option. Please try again.")
            
if __name__ == "__main__": #run main() only when executing main.py directly.
    main()
    
# huss huss huss, Cugtas 2026
