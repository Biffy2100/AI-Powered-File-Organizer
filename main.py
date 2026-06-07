from pathlib import Path
import shutil
import sys
import os

STUDY_EXTENSIONS = {
    ".pdf",
    ".doc",
    ".docx",
    ".ppt",
    ".pptx",
    ".xls",
    ".xlsx",
    ".txt",
    ".rtf",
    ".md",
}


STUDY_KEYWORDS = {
    "lecture",
    "notes",
    "study",
    "book",
    "chapter",
    "assignment",
    "guide",
    "course",
    "syllabus",
    "exam",
    "tutorial",
    "lab",
    "project",
    "research",
    "slides",
    "presentation",
}


folder_path = input("Enter the folder path to clean: ")


if os.path.exists(folder_path):
    print("Folder found!")
else:
    print("Folder does not exist.")

if ".pdf" in STUDY_EXTENSIONS:
    print("Study file")

