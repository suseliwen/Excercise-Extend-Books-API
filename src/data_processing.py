import json
from constants import DATA_PATH, CURRENT_YEAR
from pprint import pprint
from pydantic import BaseModel, Field, field_validator

def read_json(filename):
    with open(DATA_PATH/filename, "r") as file:
        data = json.load(file)

        return data


class Book(BaseModel): #Pydantic model!
    id: int
    title: str
    author: str
    year: int = Field(gt= 1500, lt= CURRENT_YEAR + 1)


class Library(BaseModel):   #Pydantic model!
    name: str
    books: list[Book]

def library_data(filename):     #Läser json-filen och validerar filen utifrån modellerna för Book och Library!
    json_data = read_json(filename)
    return Library.model_validate(json_data)    #Returnerar data som följer mina pydantic models


class YearFilter(BaseModel):
    start_year: int = Field(1800, gt=1000, lt=2026)
    end_year: int = Field(2000, gt=1000, lt=2026)

    @field_validator("end_year")
    @classmethod
    def validate_end_year(cls, value, info):
        if value <= info.data.get("start_year"):
            raise ValueError("end_year must be greater than start_year")
        return value


if __name__ == "__main__":
   library = library_data("library.json")
   pprint(library)