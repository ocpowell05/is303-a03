'''
Owen Powell
IS 303 - A03

Playlist Analyzer
This program tracks inputs of songs and analyzes it by genre.

Inputs:
- Number of songs (int)
- For each song: title (string), song length (int), genre (string)

Processes:
- Collect song data into a list of dictionaries
- Accumulator: calculate total playlist length 
- Min/Max: Find the longest song
- Filter: filter songs by genre

Outputs:
- Print each song title, song length, and genre
- Print total playlist length, longest song, and 
how many songs are in each genre
'''

#Intro message
print("Add songs to the playlist and see your song analysis!")


#Collect song data into a list of dictionaries
songs = []
add_more = "yes"
while add_more == "yes":
    song_name = input("Song name: ").title()
    song_length = int(input("Length of song (in seconds): "))

    song_genre = input("Song genre: ")

    songs_dict = {"song":song_name, "length":song_length, "genre":song_genre}
    songs.append(songs_dict)

    add_more = input("Add another song? (yes/no)").lower()

#Accumulator: calculate total playlist length
total_length = 0
for song in songs:
    total_length = total_length + song["length"]

#Min/Max: Find the longest song
longest_song = songs[0]
for song in songs:
    if song["length"] > longest_song["length"]:
        longest_song = song

# Filter: filter songs by genre
genre_dict = {}
for song in songs:
    if song["genre"] in genre_dict:
        genre_dict[song["genre"]] = genre_dict[song["genre"]] + 1
    else:
        genre_dict[song["genre"]] = 1
#OUTPUTS

#all song names, length, and genre
print(f"Here is your playlist!")
for song in songs:
    print(f"{song['song']} - {song['length']} seconds - {song['genre']}")
#total playlist length
print(f"Total length: {total_length/60:.0f} minutes long")

#longest song
print(f"Longest song: {longest_song['song']} - {longest_song['length']} seconds - {longest_song['genre']}")
#Songs by playlist
for genre, count in genre_dict.items():
    print(f"Songs in {genre} genre: {count}")
