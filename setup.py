'''
The setup.py file is a essential part of packaging and distributing python projects.
It is used by setuptools(or distutils in older python versions) to define the configuration
of your project,such as its metadata,dependencies and more
'''

#entire project whenever __int__.py file that folder consider as package
from setuptools import find_packages,setup 

# List batata hai ki aapka variable ya function list type ka hoga — aur us list ke andar kaunse type ke values honge.
# Ye sirf code readability, debugging, aur IDE suggestions improve karta hai.
# Python runtime me koi error nahi deta, bas type hint deta hai.
from typing import List

def get_requirement()->List[str]:# in a list format and string type
    """
    This function will return list of requirements
    """
    requirement_lst:List[str]=[] #requirement_lst ek string ki list hai, jo abhi empty hai.
    try:
        with open("requirement.txt","r")as file:
            #read lines from the file
            lines=file.readlines()

            #process each line
            for line in lines:
                requirement=line.strip()# if any spaces

                #ignore empty lines and -e.
                if requirement and requirement!= '-e.':
                    requirement_lst.append(requirement)
    except FileNotFoundError:
        print("requirement.txt file not found")                

    return requirement_lst

#setup metadata
setup(
    name="Network Security",
    version="0.0.1",
    author="Jagruti Chauhan",
    author_email="jagrutiparmar156@gmail.com",
    packages=find_packages(),
    install_requires=get_requirement()
)