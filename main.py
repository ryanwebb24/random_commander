import random
import ijson
import requests
import io
from PIL import Image, ImageTk
import tkinter as tk
import webbrowser


def rand_index(num):
    rnd = random.Random()
    return rnd.randint(0, num - 1)


def load_commanders(file_path):
    commanders = []
    with open(file_path, 'r') as f:
        for item in ijson.items(f, 'item'):
            if "Legendary" in item.get("type_line", "") and item.get("image_uris"):
                commanders.append(item)
    return commanders


class CommanderApp:
    def __init__(self, root, commanders):
        self.root = root
        self.commanders = commanders
        self.root.title("Random Commander Viewer")

        # Labels
        self.name_label = tk.Label(root, text="", font=("Arial", 16, "bold"))
        self.name_label.pack(pady=5)

        self.type_label = tk.Label(root, text="", font=("Arial", 12))
        self.type_label.pack(pady=5)

        # Image label
        self.image_label = tk.Label(root)
        self.image_label.pack(pady=10)

        # Buttons
        self.random_btn = tk.Button(root, text="Get Random Commander", command=self.show_random_commander)
        self.random_btn.pack(pady=10)

        self.link_btn = tk.Button(root, text="View on Scryfall", command=self.open_link, state=tk.DISABLED)
        self.link_btn.pack(pady=5)

        self.current_uri = None

    def show_random_commander(self):
        index = rand_index(len(self.commanders))
        commander = self.commanders[index]

        name = commander.get("name", "Unknown")
        type_line = commander.get("type_line", "Unknown type")
        scryfall_uri = commander.get("scryfall_uri", "")
        image_uri = commander.get("image_uris", {}).get("normal")

        # Update text
        self.name_label.config(text=name)
        self.type_label.config(text=type_line)
        self.current_uri = scryfall_uri
        self.link_btn.config(state=tk.NORMAL if scryfall_uri else tk.DISABLED)

        # Fetch and display image
        if image_uri:
            try:
                response = requests.get(image_uri)
                img_data = response.content
                img = Image.open(io.BytesIO(img_data))
                img = img.resize((300, 420))  # resize for display
                photo = ImageTk.PhotoImage(img)
                self.image_label.config(image=photo)
                self.image_label.image = photo  # keep reference
            except Exception as e:
                print(f"Error loading image: {e}")
                self.image_label.config(image="", text="Image not available")
        else:
            self.image_label.config(image="", text="No image found")

    def open_link(self):
        if self.current_uri:
            webbrowser.open(self.current_uri)


def main():
    print("Loading commanders (this might take a moment)...")
    commanders = load_commanders('all_cards.json')
    print(f"Loaded {len(commanders)} commanders.")

    root = tk.Tk()
    app = CommanderApp(root, commanders)
    root.mainloop()


if __name__ == "__main__":
    main()
