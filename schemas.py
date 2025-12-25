from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Users(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    subscription_plan_id: Optional[int]=None
    generation_credits: Optional[int]=None
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    subscription_plan_id: Optional[int]=None
    generation_credits: Optional[int]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class SubscriptionPlans(BaseModel):
    plan_name: Optional[str]=None
    max_credits: Optional[int]=None
    price_usd: Optional[float]=None
    created_at_dt: Optional[Any]=None


class ReadSubscriptionPlans(BaseModel):
    plan_name: Optional[str]=None
    max_credits: Optional[int]=None
    price_usd: Optional[float]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Documents(BaseModel):
    user_id: Optional[int]=None
    file_url: Optional[str]=None
    parsed_text_json: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadDocuments(BaseModel):
    user_id: Optional[int]=None
    file_url: Optional[str]=None
    parsed_text_json: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Resumes(BaseModel):
    user_id: Optional[int]=None
    source_document_id: Optional[int]=None
    title: Optional[str]=None
    generated_content_json: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadResumes(BaseModel):
    user_id: Optional[int]=None
    source_document_id: Optional[int]=None
    title: Optional[str]=None
    generated_content_json: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PutResumesId(BaseModel):
    id: int = Field(...)
    user_id: Optional[int]=None
    source_document_id: Optional[int]=None
    title: Optional[str]=None
    generated_content_json: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    subscription_plan_id: Optional[int]=None
    generation_credits: Optional[int]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostSubscriptionPlans(BaseModel):
    plan_name: Optional[str]=None
    max_credits: Optional[int]=None
    price_usd: Optional[Any]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutDocumentsId(BaseModel):
    id: int = Field(...)
    user_id: Optional[int]=None
    file_url: Optional[str]=None
    parsed_text_json: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: int = Field(...)
    email: Optional[str]=None
    password_hash: Optional[str]=None
    subscription_plan_id: Optional[int]=None
    generation_credits: Optional[int]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostDocuments(BaseModel):
    user_id: Optional[int]=None
    file_url: Optional[str]=None
    parsed_text_json: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostResumes(BaseModel):
    user_id: Optional[int]=None
    source_document_id: Optional[int]=None
    title: Optional[str]=None
    generated_content_json: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutSubscriptionPlansId(BaseModel):
    id: int = Field(...)
    plan_name: Optional[str]=None
    max_credits: Optional[int]=None
    price_usd: Optional[Any]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetDocumentsIdQueryParams(BaseModel):
    """Query parameter validation for get_documents_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetSubscriptionPlansIdQueryParams(BaseModel):
    """Query parameter validation for get_subscription_plans_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteDocumentsIdQueryParams(BaseModel):
    """Query parameter validation for delete_documents_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteSubscriptionPlansIdQueryParams(BaseModel):
    """Query parameter validation for delete_subscription_plans_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetResumesIdQueryParams(BaseModel):
    """Query parameter validation for get_resumes_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteResumesIdQueryParams(BaseModel):
    """Query parameter validation for delete_resumes_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
