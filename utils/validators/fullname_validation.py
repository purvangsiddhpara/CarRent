import re
def fullname_validation(fullname: str) -> bool:

    pattern = r"^[A-Za-z\s\.'-]+$"
    match= re.match(pattern, fullname) 
    return match is not None