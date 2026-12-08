class NotesFile:
    def __init__(self, file_name: str):
        self.file_name = file_name

    def write(self, lines: list):
        with open(self.file_name, 'w') as file:
            for line in lines:
                file.write(f"{line}\n")

    def append(self, line: str):
        with open(self.file_name, 'a') as file:
            file.write(f"{line}\n")

    def read_all(self):
        with open(self.file_name, 'r') as file:
            return file.read()

    def read_lines(self):
        with open(self.file_name, 'r') as file:
            for number, line in enumerate(file, start=1):
                print(f"{number}. {line.strip()}")

    def __str__(self):
        return f"NotesFile(file_name={self.file_name})"

notes = NotesFile(file_name='day2_notes.txt')
print(notes)

notes.write(lines=['Day 2 of my ML internship', 'Learned Git branches'])
notes.append(line='Learned Python OOP')
notes.append(line='Learned exception and file handling')

print(notes.read_all())
notes.read_lines()

try:
    missing = NotesFile(file_name='missing.txt')
    missing.read_all()
except FileNotFoundError:
    print('missing.txt does not exist')