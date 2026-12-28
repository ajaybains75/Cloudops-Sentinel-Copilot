from pathlib import Path

# list of directories to create
directories = [
    "src",
    "documents",
    "templates",
    "static",
    "uploads",
    "data"
]
# list of the files

files = [
    # Root files
    "app.py",
    "data_ingestion.py",
    "requirements.txt",
    "Dockerfile",
    ".env",

    # Source files
    "src/__init__.py",
    "src/config.py",
    "src/db.py",
    "src/ingestion.py",
    "src/models.py",
    "src/self_rag.py",
    "src/vectorstore.py",

    # Frontend
    "templates/index.html",
    "static/styles.css",
    "static/app.js",
]

def Create_project_structure():
    #create Directories and files
    for directory in directories:
        Path(directory).mkdir(exist_ok=True)
    
    for file in files:
        Path(file).touch(exist_ok=True)
    print("Project structure created successfully.")

if __name__ == "__main__":
    Create_project_structure()