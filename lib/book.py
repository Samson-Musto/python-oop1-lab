#!/usr/bin/env python3

class Book:
    # Initialize a book with a title and page count.
    def __init__(self, title, page_count):
        self.title = title
        self.page_count = page_count

    # Get the current page count.
    @property
    def page_count(self):
        return self._page_count

    # Validate that the page count is an integer.

    @page_count.setter
    def page_count(self, value):
        if isinstance(value, int):
            self._page_count = value
        else:
            print("page_count must be an integer")

    # Display a message when the reader turns the page.        

    def turn_page(self):
        print("Flipping the page...wow, you read fast!")

    
        