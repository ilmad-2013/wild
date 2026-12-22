
class Animal:
    def __init__(self, name, habitat, diet, lifespan, speed):
        self.name = name
        self.habitat = habitat
        self.diet = diet
        self.lifespan = lifespan
        self.speed = speed

    def display_info(self):
        print("\n--- WILDLIFE INFORMATION ---")
        print("Animal:", self.name)
        print("Habitat:", self.habitat)
        print("Diet:", self.diet)
        print("Average Lifespan:", self.lifespan)
        print("Top Speed:", self.speed)


# Creating animal objects
lion = Animal("Lion", "Savannah", "Carnivore", "10-15 years", "80 km/h")
elephant = Animal("Elephant", "Grasslands", "Herbivore", "60-70 years", "40 km/h")
giraffe = Animal("Giraffe", "Woodlands", "Herbivore", "25 years", "60 km/h")
cheetah = Animal("Cheetah", "Open grasslands", "Carnivore", "10-12 years", "100 km/h")
zebra = Animal("Zebra", "Savannah", "Herbivore", "20-25 years", "65 km/h")

animals = [lion, elephant, giraffe, cheetah, zebra]

print("WELCOME TO THE WILDLIFE INFORMATION DISPLAY")

while True:
    print("\nAvailable Animals:")
    for index, animal in enumerate(animals, start=1):
        print(f"{index}. {animal.name}")

    print("0. Exit")

    choice = input("\nChoose an animal: ")

    if choice == "0":
        print("Thank you for visiting!")
        break

    if choice.isdigit() and 1 <= int(choice) <= len(animals):
        animals[int(choice) - 1].display_info()
    else:
        print("Invalid choice. Please try again.")
