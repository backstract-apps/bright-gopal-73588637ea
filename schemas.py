from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Users(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    username: Optional[str]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    status: Optional[str]=None
    is_verified: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    deleted_at: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    username: Optional[str]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    status: Optional[str]=None
    is_verified: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    deleted_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Tasks(BaseModel):
    user_id: Optional[int]=None
    title: Optional[str]=None
    description: Optional[str]=None
    status: Optional[str]=None
    priority: Optional[int]=None
    due_date: Optional[Any]=None
    is_completed: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    deleted_at: Optional[Any]=None


class ReadTasks(BaseModel):
    user_id: Optional[int]=None
    title: Optional[str]=None
    description: Optional[str]=None
    status: Optional[str]=None
    priority: Optional[int]=None
    due_date: Optional[Any]=None
    is_completed: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    deleted_at: Optional[Any]=None
    class Config:
        from_attributes = True




class PostTasks(BaseModel):
    user_id: Optional[int]=None
    title: Optional[str]=None
    description: Optional[str]=None
    status: Optional[str]=None
    priority: Optional[int]=None
    due_date: Optional[str]=None
    is_completed: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None
    deleted_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutTasksId(BaseModel):
    id: Optional[int]=None
    user_id: Optional[int]=None
    title: Optional[str]=None
    description: Optional[str]=None
    status: Optional[str]=None
    priority: Optional[int]=None
    due_date: Optional[str]=None
    is_completed: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None
    deleted_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    username: Optional[str]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    status: Optional[str]=None
    is_verified: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None
    deleted_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Optional[int]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    username: Optional[str]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    status: Optional[str]=None
    is_verified: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None
    deleted_at: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class DeleteTasksIdQueryParams(BaseModel):
    """Query parameter validation for delete_tasks_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetTasksIdQueryParams(BaseModel):
    """Query parameter validation for get_tasks_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
