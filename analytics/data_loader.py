import csv


class DataLoader:

    def __init__(self, filename):
        self.filename = filename
        self.students = []

    def load(self):

        try:
            with open(self.filename, "r", encoding="utf-8") as file:

                reader = csv.DictReader(file, delimiter=';')

                self.students = list(reader)

                print(f"{len(self.students)} students loaded.")

        except FileNotFoundError:
            print("CSV file not found.")

        except Exception as e:
            print("Error:", e)

    def preview(self):

        print("Preview:")

        for student in self.students[:5]:
            print(student)