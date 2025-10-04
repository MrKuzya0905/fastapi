from fastapi import FastAPI, Query, HTTPException, status, Path
import uvicorn


app = FastAPI()

users = []


@app.post("/add_user/")
def add_user(name: str = Query(..., description="Add user")):
    if name not in users:
        users.append(name)
        return dict(msg=f"user '{name}' added.")
    else:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="user already exists.")
    

@app.get("/users/")
async def get_users():
    return dict(users=users)

@app.get("/users/{index}")
async def get_user(index: int = Path(..., description="Index of the user to retrieve")):
    if 0 <= index < len(users):
        return dict(subject=users[index])
    else:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="user not found.")
    
@app.put("/users/{index}/")
async def update_user(index: int = Path(..., description="Index of the user to update"),
                         name: str = Query(..., description="New name for the user")):
    if 0 <= index < len(users):
        users[index] = name
        return dict(msg=f"user at index {index} updated to '{name}'.")
    else:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="user not found.")
    

@app.delete("/users/{index}/")
async def delete_user(index: int = Path(..., description="Index of the user to delete")):
    if 0 <= index < len(users):
        removed_subject = users.pop(index)
        return dict(msg=f"user '{removed_subject}' at index {index} deleted.")
    else:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="user not found.")


if __name__ == "__main__":
    uvicorn.run("main:app", reload=True)