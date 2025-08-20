# People Manager (Console App)

A simple Python console application to manage people, their roles, and leave status.  
Data is stored in a JSON file.

## Features
- Add a person
- List people and their roles
- Delete a person
- Mark a person as on leave
- End leave for a person
- Check if a person is on leave

## Installation

```bash
git clone https://github.com/TTanoz/people-manager.git
cd people-manager
python -m venv venv
venv\Scripts\activate   # On Windows
# source venv/bin/activate  # On Linux/Mac
pip install -r requirements.txt
```

## Usage

```bash
python src/app.py
```

## Data

Application reads/writes data from **people.json**  

Example file provided: **people.example.json**  

To start fresh, copy it:

```bash
cp people.example.json people.json
```

## License

MIT
