import random

song_library = {
    "Moon Cheese": {
        "Artist": "Galactic Mice",
        "Album": "Space Rats",
        "Year": "2023",
        "Genre": "Electronic",
        "Duration": 300
    },
    "Dance of the Marshmallows": {
        "Artist": "Sugar Symphony",
        "Album": "Candy Orchestra",
        "Year": "2022",
        "Genre": "Classical",
        "Duration": 270
    },
    "The Lonely Broccoli": {
        "Artist": "Veggie Vibes",
        "Album": "Kitchen Jams",
        "Year": "2021",
        "Genre": "Pop",
        "Duration": 210
    },
    "The Mysterious Sock": {
        "Artist": "Laundry Legends",
        "Album": "Washing Tunes",
        "Year": "2024",
        "Genre": "Rock",
        "Duration": 240
    },
    "Under the Bed": {
        "Artist": "Monster Melodies",
        "Album": "Nightmare Notes",
        "Year": "2023",
        "Genre": "Alternative",
        "Duration": 180
    },
    "Pajama Party on Pluto": {
        "Artist": "Starry Siblings",
        "Album": "Planetary Playtime",
        "Year": "2024",
        "Genre": "Dance",
        "Duration": 330
    }
}

playlists = {}


def print_song_library():    

    print("\nSong Library:")
    print("=" * 101) 
    
    print(f"   {'Title':27} {'Artist':18} {'Album':20} {'Year':6}",
          f"{'Genre':13} Duration")
    print("=" * 101)
    
    for i, song_title in enumerate(song_library.keys(), 1):
        song_details = song_library[song_title]
        artist, album = song_details["Artist"], song_details["Album"]
        year, genre = song_details["Year"], song_details["Genre"]
        duration = song_details["Duration"]
        minutes, seconds = duration // 60, duration % 60
        
        print(f"{i:<2} {song_title:27} {artist:18} {album:20}",
              f"{year:6} {genre:13} {minutes:2}:{seconds:02}")


def print_playlists():

    print("\nPlaylists:")
    for i, playlist_name in enumerate(playlists, 1):
        print(f"\n{i}. {playlist_name}:")
        print("-"*60) 
        
        print(f"   {'Title':27} {'Artist':18} Duration")
        print("-"*60)
        print_playlist(playlist_name)


def print_playlist(playlist_name):

    total = 0
    for i, song_title in enumerate(playlists[playlist_name], 1):
        artist_help = song_library[song_title]
        artist = artist_help["Artist"]
        duration_help = song_library[song_title]
        duration = duration_help["Duration"]
        print(f"   {song_title:27} {artist:18} {duration}")
        total += duration
        
    second = total % 60
    minute = int((total-second)/60)
    print("-"*60)
    if len(str(second)) == 1:
        print(f"Total duration: {minute}:{second}0")
    elif len(str(second)) == 2:
        print(f"Total duration: {minute}:{second}")
    print("-"*60)


def create_playlist():
    
    playlist_name = input("Name: ")
    playlists.update({playlist_name: []})
    print(f"Playlist {playlist_name} was created!")
    

def add_song_to_playlist():
    
    print_playlists()
    playlist_num = int(input("\nChoose a playlist number: "))
    
    playlist_names = list(playlists.keys())
    playlist_name = playlist_names[playlist_num - 1]
    
    print_song_library()
    song_num = int(input("\nChoose a song number to add: "))
    
    song_titles = list(song_library.keys())
    song_title = song_titles[song_num - 1]
    
    playlist = playlists[playlist_name]
    playlist.append(song_title)
    
    print(f"Song '{song_title}' added to playlist '{playlist_name}'!")
    

def remove_song_from_playlist():
    
    print_playlists()
    
    playlist_num = int(input("\nChoose a playlist number: "))
    playlist_names = list(playlists.keys())
    playlist_name = playlist_names[playlist_num - 1]
    playlist = playlists[playlist_name]

    song_num = int(input("\nChoose a song number to remove: "))
    removed_song = playlist.pop(song_num - 1)
    print(f"Removed '{removed_song}' from playlist '{playlist_name}'.")


def shuffle_playlist():
    
    print_playlists()
    playlist_num = int(input("\nChoose a playlist number: "))
    playlist_names = list(playlists.keys())
    playlist_name = playlist_names[playlist_num - 1]
    playlist = playlists[playlist_name]
    random.shuffle(playlist)
    print(f"Playlist '{playlist_name}' shuffled!")


def search_songs():
    """ OPTIONAL ENHANCEMENT:
        Search for songs by any of their details.
        
        > Prompt the user for a search term and search each song detail
          (including the song title) to see if it contains the search term
          as a substring (e.g., 'dance' is found as part of a song title
          and as a genre).
          
        > Display every matched song along with all its song details.  
    """
    print("\n *** OPTIONAL ENHANCEMENT: Song Search ***\n")
    print("This is currently just a stub.")


def main():
     
    print("\nWelcome to the Music Playlist Creator!")
    print("Please choose one of the following options at a time.")
    
    while True:
        print("\nMain Menu:")
        print("----------------------------")
        print("1. Display Song Library")
        print("2. Display Playlists")
        print("3. Create Playlist")
        print("4. Add Song to Playlist")
        print("5. Remove Song from Playlist")
        print("6. Shuffle Playlist")
        print("7. Search Songs")
        print("8. Quit")
        print("----------------------------")
        choice = input("Choose an option (1-8): ")
        if choice == "1":
            print_song_library()
        elif choice == "2":
            print_playlists()
        elif choice == "3":
            create_playlist()
        elif choice == "4":
            add_song_to_playlist()
        elif choice == "5":
            remove_song_from_playlist()
        elif choice == "6":
            shuffle_playlist()
        elif choice == "7":
            search_songs()
        elif choice == "8":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")

main()