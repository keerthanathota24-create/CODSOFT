print(" Recommendation System ")
choice = input("Choose a category (movies/books/music): ").lower()
if choice == "movies":
    print("Recommended Movie: Avengers")
elif choice == "books":
    print("Recommended Book: Harry Potter")
elif choice == "music":
    print("Recommended Song: Shape of You")
else:
    print("Sorry, category not found.")