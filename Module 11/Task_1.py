class Publication:
    def __init__(self, name):
        self.name = name

class Book(Publication):
    def __init__(self, name, author, page_count):
        super().__init__(name)
        self.author = author
        self.page_count = page_count

    def print_information(self):
        print("Book Information:")
        print(f"  Name: {self.name}")
        print(f"  Author: {self.author}")
        print(f"  Pages: {self.page_count}")
        print()

class Magazine(Publication):
    def __init__(self, name, chief_editor):
        super().__init__(name)
        self.chief_editor = chief_editor

    def print_information(self):
        print("Magazine Information:")
        print(f"  Name: {self.name}")
        print(f"  Chief Editor: {self.chief_editor}")
        print()


magazine1 = Magazine("Donald Duck", "Aki Hyyppä")
book1 = Book("Compartment No. 6", "Rosa Liksom", 192)

magazine1.print_information()
book1.print_information()