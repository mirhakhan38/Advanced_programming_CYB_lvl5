import requests
import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk
from io import BytesIO
import random
class PokemonAPI:
    BASE_URL = "https://pokeapi.co/api/v2/pokemon/"

    def get_pokemon(self, identifier):
        response = requests.get(self.BASE_URL + str(identifier).lower())

        if response.status_code != 200:
            raise ValueError("Pokémon not found")

        return response.json()
class Pokemon:
    def __init__(self, data):
        self.name = data["name"].capitalize()
        self.image_url = data["sprites"]["front_default"]
        self.types = [t["type"]["name"].capitalize() for t in data["types"]]
        self.abilities = [a["ability"]["name"].capitalize() for a in data["abilities"]]
        self.stats = {s["stat"]["name"]: s["base_stat"] for s in data["stats"]}
class PokemonApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Pokémon Explorer")
        self.root.geometry("550x600")
        self.root.configure(bg="#F5F7FA")

        self.api = PokemonAPI()

        #header
        header = tk.Frame(root, bg="#EF5350", height=60)
        header.pack(fill="x")

        tk.Label(
            header,
            text="Pokémon Explorer",
            bg="#EF5350",
            fg="white",
            font=("Helvetica", 18, "bold")
        ).pack(pady=15)

        #main content
        content = tk.Frame(root, bg="#F5F7FA")
        content.pack(pady=15)

        #Input
        tk.Label(
            content,
            text="Enter Pokémon Name or ID",
            bg="#F5F7FA",
            font=("Helvetica", 11, "bold")
        ).grid(row=0, column=0, columnspan=2, pady=5)

        self.entry = tk.Entry(content, font=("Helvetica", 12), width=25)
        self.entry.grid(row=1, column=0, columnspan=2, pady=5)

        #Buttons
        self.search_btn = tk.Button(
            content,
            text="Search",
            bg="#42A5F5",
            fg="white",
            font=("Helvetica", 11, "bold"),
            width=15,
            command=self.search_pokemon
        )
        self.search_btn.grid(row=2, column=0, pady=10, padx=5)

        self.random_btn = tk.Button(
            content,
            text="Random",
            bg="#66BB6A",
            fg="white",
            font=("Helvetica", 11, "bold"),
            width=15,
            command=self.random_pokemon
        )
        self.random_btn.grid(row=2, column=1, pady=10, padx=5)

        #Image
        self.image_label = tk.Label(content, bg="#F5F7FA")
        self.image_label.grid(row=3, column=0, columnspan=2, pady=15)

        #Info Card
        self.info_label = tk.Label(
            content,
            text="",
            bg="white",
            fg="#333333",
            justify="left",
            font=("Helvetica", 10),
            width=40,
            height=12,
            relief="groove",
            bd=2,
            padx=10,
            pady=10
        )
        self.info_label.grid(row=4, column=0, columnspan=2, pady=10)
    def search_pokemon(self):
        identifier = self.entry.get().strip()
        if not identifier:
            messagebox.showwarning("Input Error", "Please enter a Pokémon name or ID.")
            return
        self.load_pokemon(identifier)

    def random_pokemon(self):
        random_id = random.randint(1, 1010)
        self.load_pokemon(random_id)
    def load_pokemon(self, identifier):
        try:
            data = self.api.get_pokemon(identifier)
            pokemon = Pokemon(data)

            info_text = (
                f"Name: {pokemon.name}\n\n"
                f"Types: {', '.join(pokemon.types)}\n\n"
                f"Abilities: {', '.join(pokemon.abilities)}\n\n"
                f"Stats:\n"
                f"HP: {pokemon.stats.get('hp')}\n"
                f"Attack: {pokemon.stats.get('attack')}\n"
                f"Defense: {pokemon.stats.get('defense')}\n"
                f"Speed: {pokemon.stats.get('speed')}"
            )

            self.info_label.config(text=info_text)

            image_data = requests.get(pokemon.image_url).content
            image = Image.open(BytesIO(image_data))
            image = image.resize((180, 180))
            photo = ImageTk.PhotoImage(image)

            self.image_label.config(image=photo)
            self.image_label.image = photo

        except Exception as error:
            messagebox.showerror("Error", str(error))
if __name__ == "__main__":
    root = tk.Tk()
    app = PokemonApp(root)
    root.mainloop()
