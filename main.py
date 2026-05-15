class Computer:
    def __init__(self, brand, ram):
        self.brand = brand
        self.ram = ram

    def start(self):
        print(self.brand, "yoqildi")

    def info(self):
        print("Brand:", self.brand)
        print("RAM:", self.ram)

computers = []

computers.append(Computer("HP", 16))
computers.append(Computer("Dell", 8))
computers.append(Computer("Lenovo", 32))

for computer in computers:
    computer.start()
    computer.info()
    print("-----------")
