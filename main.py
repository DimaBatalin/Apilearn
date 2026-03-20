from fastapi import FastAPI
from classes import (
    UserCreate,
    UserResponse,
    ItemCreate,
    ItemResponse,
    FilterUsersRequest,
    FilterUsersResponse,
    UserUpdate,
)
import random
import string
from typing import Dict

app = FastAPI()

users_db: Dict[int, UserResponse] = {}


def generate_random_id() -> int:
    return random.randint(1, 1000000)


def generate_random_username() -> str:
    length = random.randint(3, 50)
    letters_digits = string.ascii_letters + string.digits
    return "".join(random.choice(letters_digits) for _ in range(length))


def generate_random_email() -> str:
    local_part = generate_random_username().lower()
    domain = random.choice(["example.com", "test.com", "demo.org"])
    return f"{local_part}@{domain}"


def generate_random_full_name() -> str:
    length = random.randint(3, 100)
    letters = string.ascii_letters
    return "".join(random.choice(letters) for _ in range(length))


def generate_random_age() -> int:
    return random.randint(18, 120)


def generate_random_is_active() -> bool:
    return random.choice([True, False])


@app.post("/users")
def create_user(user: UserCreate):
    user_id = generate_random_id()

    while user_id in users_db:
        user_id = generate_random_id()

    new_user = UserResponse(
        id=user_id,
        username=user.username,
        email=user.email,
        full_name=user.full_name,
        age=user.age,
        is_active=user.is_active,
    )
    users_db[user_id] = new_user
    return new_user


@app.post("/items", response_model=ItemResponse)
def create_item(item: ItemCreate):
    final_price = item.price * (1 + item.tax / 100)
    item_dict = item.dict()
    item_dict["final_price"] = round(final_price, 2)
    return item_dict


@app.post("/filter-users", response_model=FilterUsersResponse)
def filter_users(request: FilterUsersRequest):
    users = request.users
    filters = request.filters
    filtered = users
    if filters.min_age is not None:
        filtered = [u for u in filtered if u.age >= filters.min_age]
    if filters.max_age is not None:
        filtered = [u for u in filtered if u.age <= filters.max_age]
    if filters.active_only:
        filtered = [u for u in filtered if u.active]
    return FilterUsersResponse(
        total_input=len(users),
        filtered_count=len(filtered),
        filtered_users=filtered,
        applied_filters=filters,
    )


@app.put("/users/{user_id}", response_model=UserResponse)
def update_user(user_id: int, update: UserUpdate):
    if user_id not in users_db:
        return {"status_code": 404, "detail": "User not found"}
    update_data = update.dict(exclude_unset=True)
    new_username = generate_random_username()
    new_email = (
        update_data.get("email") if "email" in update_data else generate_random_email()
    )
    new_full_name = (
        update_data.get("full_name")
        if "full_name" in update_data
        else generate_random_full_name()
    )
    new_age = update_data.get("age") if "age" in update_data else generate_random_age()
    new_is_active = (
        update_data.get("is_active")
        if "is_active" in update_data
        else generate_random_is_active()
    )
    updated_user = UserResponse(
        id=user_id,
        username=new_username,
        email=new_email,
        full_name=new_full_name,
        age=new_age,
        is_active=new_is_active,
    )
    users_db[user_id] = updated_user
    return updated_user
