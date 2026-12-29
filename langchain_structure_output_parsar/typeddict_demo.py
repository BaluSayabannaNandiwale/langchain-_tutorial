"""Typeddict Demo example."""

from typing import TypedDict

class Person(TypeDict):
    name:str
    age:int


new_person:Person={'name':'nitish','age':'35'}

print(new_person)
