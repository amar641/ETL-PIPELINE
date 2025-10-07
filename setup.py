'''
The setup script. is an essential part of a Python project, used for packaging and distributing the project.
It typically includes metadata about the project, such as its name, version, author, and dependencies'''

from setuptools import setup, find_packages
from typing import List
requirement_lst: List[str] = []
def get_requirements(file_path: str) -> List[str]:
    """Read the requirements from a file and return them as a list."""
    try:
        with open('requirements.txt', 'r') as file:
            ##read lines
            lines = file.readlines()
            for line in lines:
                ##strip whitespace
                requirement = line.strip()
                ##ignore comments and empty lines and -e.   
                if requirement and not requirement.startswith('#') and requirement != '-e.':
                    requirement_lst.append(requirement)
        return requirement_lst
    except FileNotFoundError:
        return []
setup(
    name='ETL-PIPELINE',
    version='0.0.1',
    author='Amar/Bunny',
    author_email="amareshbharangar@gmail.com",
    packages=find_packages(),
    install_requires=get_requirements('requirements.txt')
)