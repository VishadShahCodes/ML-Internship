def write_notes(file_name: str, lines: list):
    with open(file_name, 'w') as file:
        for line in lines:
            file.write(f"{line}\n")

def add_note(file_name: str, line: str):
    with open(file_name, 'a') as file:
        file.write(f"{line}\n")

def read_notes(file_name: str):
    with open(file_name, 'r') as file:
        for number, line in enumerate(file, start=1):
            print(f"{number}. {line.strip()}")

write_notes(file_name='notes.txt', lines=['Day 1 of my ML internship', 'Learned Git and GitHub'])
add_note(file_name='notes.txt', line='Learned Python basics')
read_notes(file_name='notes.txt')