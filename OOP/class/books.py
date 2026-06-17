class Book:
    def __init__(self,title, author, pages):
        self.title = title
        self.author = author
        self.pages = pages

    def show_info(self):
        print(F"Title: {self.title}")
        print(F"Author: {self.author}")
        print(F"Pages: {self.pages}")

book1=Book("Shum bola","Abbdulla qodiriy",100)
book2=Book("Shum bola","Abbdulla qodiriy",100)
book1.show_info()
book2.show_info()