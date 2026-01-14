from fastapi import APIRouter, HTTPException
from src.schemas.user_schema import UserCreate, UserUpdate, UserResponse

router = APIRouter(prefix="/users", tags=["Users"])

# in memory
users_db: list[UserResponse] = []
user_id_counter = 1

# create new user
@router.post("/",response_model=UserResponse)
def create_user(user: UserCreate):
    global user_id_counter

    new_user = UserResponse(
        id=user_id_counter,
        name=user.name,
        email=user.email
    )

    users_db.append(new_user)
    user_id_counter+=1

    return new_user

# get all users
@router.get("/",response_model=list[UserResponse])
def get_users():
    return users_db

# get specific user by id
@router.get("/{user_id}", response_model=UserResponse)
def get_user(user_id: int):
    for user in users_db:
        if user.id == user_id:
            return user
    raise HTTPException(status_code=404, detail="User not found")

# update user
@router.put("/{user_id}",response_model=UserResponse)
def update_user(user_id: int, data: UserUpdate):
    for user in users_db:
        if user.id ==  user_id:
            if data.name is not None:
                user.name = data.name
            if data.email is not None:
                user.email = data.email
            return user
    raise HTTPException(status_code=404, detail="User not found")


# delete user
@router.delete("/{user_id}")
def delete_user(user_id: int):
    global users_db
    users_db = [u for u in users_db if u.id != user_id]
    return {"message":"User deleted"}