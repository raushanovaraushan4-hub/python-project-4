from analytics import FileManager
from analytics import DataLoader
from analytics import ResultSaver
from analytics import Report
from analytics.analyser import CountryAnalyser
from analytics.analyser import GpaAnalyser


fm = FileManager("students.csv")

fm.check_file()

fm.create_output_folder()


dl = DataLoader("students.csv")

dl.load()

dl.preview()


analyser = GpaAnalyser(dl.students)

print(analyser)

analyser.analyse()

analyser.print_results()


saver = ResultSaver(analyser.result, "output/result.json")

report = Report(analyser, saver)

report.generate()

analysers = [
    GpaAnalyser(dl.students),
    CountryAnalyser(dl.students)
]

for a in analysers:
    a.analyse()
    a.print_results()