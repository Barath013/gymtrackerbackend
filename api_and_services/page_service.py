from pydantic import BaseModel

class addex(BaseModel):
    day : str
    name : str
    set : str
    rep :str
    weight : str

class editex(BaseModel):
    day : str
    oldname : str
    newname : str
    set : str
    rep :str
    weight : str

class exsplit(BaseModel):
    sun : str    
    mon : str
    tue : str
    wed : str
    thur : str
    fri : str
    sat : str
