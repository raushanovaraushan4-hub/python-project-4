class DataAnalyser:

    def __init__(self, students):

        self.students = students
        self.result = {}

    def analyse(self):

        print("Not implemented — use a child class")

    def print_results(self):

        for key, value in self.result.items():
            print(f"{key}: {value}")

    def __str__(self):

        return f"DataAnalyser: base class, {len(self.students)} students"


class GpaAnalyser(DataAnalyser):

    def __init__(self, students):

        super().__init__(students)

    def analyse(self):

        gpas = list(map(lambda s: float(s["GPA"]), self.students))

        high_performers = list(filter(lambda g: g > 3.5, gpas))

        self.result = {
            "total_students": len(self.students),
            "average_gpa": round(sum(gpas) / len(gpas), 2),
            "max_gpa": max(gpas),
            "min_gpa": min(gpas),
            "high_performers": len(high_performers)
        }

    def print_results(self):

        print("=" * 30)
        print("GPA ANALYSIS REPORT")
        print("=" * 30)

        super().print_results()

        print("=" * 30)

    def __str__(self):

        return f"GpaAnalyser: GPA Statistics, {len(self.students)} students"

class CountryAnalyser(DataAnalyser):

        def analyse(self):
            countries = []

            for student in self.students:
                countries.append(student["country"])

            self.result = {
                "total_countries": len(set(countries))
            }

        def print_results(self):
            print("Country Analysis")

            super().print_results()