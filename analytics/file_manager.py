import os


class FileManager:

    def __init__(self, filename):
        self.filename = filename

    def check_file(self):

        if os.path.exists(self.filename):
            print(f"{self.filename} found.")
        else:
            print(f"{self.filename} not found.")

    def create_output_folder(self):

        if not os.path.exists("output"):
            os.mkdir("output")
            print("Output folder created.")
        else:
            print("Output folder already exists.")