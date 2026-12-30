from fastapi import FastAPI

app = FastAPI()

# BEGIN (write your solution here)
@app.get("/square")
def get_square(number=None):
    if number is None:
        return {"number": None, "square": None}
    number = int(number)
    return {"number": number, "square": number * number}
# END
