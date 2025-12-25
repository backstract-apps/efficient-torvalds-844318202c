from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


def convert_to_datetime(date_string):
    if date_string is None:
        return datetime.now()
    from fastapi import HTTPException

    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                raise HTTPException(
                    status_code=422,
                    detail=f"Improper format in datetime: {date_string}",
                )
    else:
        try:
            return datetime.strptime(date_string, "%Y-%m-%d")
        except ValueError:
            raise HTTPException(
                status_code=422, detail=f"Improper format in datetime: {date_string}"
            )


async def get_documents(db: Session):

    query = db.query(models.Documents)

    documents_all = query.all()
    documents_all = (
        [new_data.to_dict() for new_data in documents_all]
        if documents_all
        else documents_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"documents_all": documents_all},
    }
    return res


async def get_documents_id(db: Session, id: int):

    query = db.query(models.Documents)
    query = query.filter(and_(models.Documents.id == id))

    documents_one = query.first()

    documents_one = (
        (
            documents_one.to_dict()
            if hasattr(documents_one, "to_dict")
            else vars(documents_one)
        )
        if documents_one
        else documents_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"documents_one": documents_one},
    }
    return res


async def put_resumes_id(db: Session, raw_data: schemas.PutResumesId):
    id: int = raw_data.id
    user_id: int = raw_data.user_id
    source_document_id: int = raw_data.source_document_id
    title: str = raw_data.title
    generated_content_json: str = raw_data.generated_content_json
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Resumes)
    query = query.filter(and_(models.Resumes.id == id))
    resumes_edited_record = query.first()

    if resumes_edited_record:
        for key, value in {
            "id": id,
            "title": title,
            "user_id": user_id,
            "created_at_dt": created_at_dt,
            "source_document_id": source_document_id,
            "generated_content_json": generated_content_json,
        }.items():
            setattr(resumes_edited_record, key, value)

        db.commit()

        # db.refresh(resumes_edited_record)

        resumes_edited_record = (
            resumes_edited_record.to_dict()
            if hasattr(resumes_edited_record, "to_dict")
            else vars(resumes_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"resumes_edited_record": resumes_edited_record},
    }
    return res


async def get_subscription_plans_id(db: Session, id: int):

    query = db.query(models.SubscriptionPlans)
    query = query.filter(and_(models.SubscriptionPlans.id == id))

    subscription_plans_one = query.first()

    subscription_plans_one = (
        (
            subscription_plans_one.to_dict()
            if hasattr(subscription_plans_one, "to_dict")
            else vars(subscription_plans_one)
        )
        if subscription_plans_one
        else subscription_plans_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"subscription_plans_one": subscription_plans_one},
    }
    return res


async def get_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    users_one = query.first()

    users_one = (
        (users_one.to_dict() if hasattr(users_one, "to_dict") else vars(users_one))
        if users_one
        else users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_one": users_one},
    }
    return res


async def post_users(db: Session, raw_data: schemas.PostUsers):
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    subscription_plan_id: int = raw_data.subscription_plan_id
    generation_credits: int = raw_data.generation_credits
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "email": email,
        "created_at_dt": created_at_dt,
        "password_hash": password_hash,
        "generation_credits": generation_credits,
        "subscription_plan_id": subscription_plan_id,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    # db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def get_subscription_plans(db: Session):

    query = db.query(models.SubscriptionPlans)

    subscription_plans_all = query.all()
    subscription_plans_all = (
        [new_data.to_dict() for new_data in subscription_plans_all]
        if subscription_plans_all
        else subscription_plans_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"subscription_plans_all": subscription_plans_all},
    }
    return res


async def post_subscription_plans(db: Session, raw_data: schemas.PostSubscriptionPlans):
    plan_name: str = raw_data.plan_name
    max_credits: int = raw_data.max_credits
    price_usd: float = raw_data.price_usd
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "plan_name": plan_name,
        "price_usd": price_usd,
        "max_credits": max_credits,
        "created_at_dt": created_at_dt,
    }
    new_subscription_plans = models.SubscriptionPlans(**record_to_be_added)
    db.add(new_subscription_plans)
    db.commit()
    # db.refresh(new_subscription_plans)
    subscription_plans_inserted_record = new_subscription_plans.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "subscription_plans_inserted_record": subscription_plans_inserted_record
        },
    }
    return res


async def put_documents_id(db: Session, raw_data: schemas.PutDocumentsId):
    id: int = raw_data.id
    user_id: int = raw_data.user_id
    file_url: str = raw_data.file_url
    parsed_text_json: str = raw_data.parsed_text_json
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Documents)
    query = query.filter(and_(models.Documents.id == id))
    documents_edited_record = query.first()

    if documents_edited_record:
        for key, value in {
            "id": id,
            "user_id": user_id,
            "file_url": file_url,
            "created_at_dt": created_at_dt,
            "parsed_text_json": parsed_text_json,
        }.items():
            setattr(documents_edited_record, key, value)

        db.commit()

        # db.refresh(documents_edited_record)

        documents_edited_record = (
            documents_edited_record.to_dict()
            if hasattr(documents_edited_record, "to_dict")
            else vars(documents_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"documents_edited_record": documents_edited_record},
    }
    return res


async def delete_documents_id(db: Session, id: int):

    query = db.query(models.Documents)
    query = query.filter(and_(models.Documents.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        documents_deleted = record_to_delete.to_dict()
    else:
        documents_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"documents_deleted": documents_deleted},
    }
    return res


async def get_users(db: Session):

    query = db.query(models.Users)

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_all": users_all},
    }
    return res


async def delete_subscription_plans_id(db: Session, id: int):

    query = db.query(models.SubscriptionPlans)
    query = query.filter(and_(models.SubscriptionPlans.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        subscription_plans_deleted = record_to_delete.to_dict()
    else:
        subscription_plans_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"subscription_plans_deleted": subscription_plans_deleted},
    }
    return res


async def delete_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        users_deleted = record_to_delete.to_dict()
    else:
        users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_deleted": users_deleted},
    }
    return res


async def get_resumes_id(db: Session, id: int):

    query = db.query(models.Resumes)
    query = query.filter(and_(models.Resumes.id == id))

    resumes_one = query.first()

    resumes_one = (
        (
            resumes_one.to_dict()
            if hasattr(resumes_one, "to_dict")
            else vars(resumes_one)
        )
        if resumes_one
        else resumes_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"resumes_one": resumes_one},
    }
    return res


async def put_users_id(db: Session, raw_data: schemas.PutUsersId):
    id: int = raw_data.id
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    subscription_plan_id: int = raw_data.subscription_plan_id
    generation_credits: int = raw_data.generation_credits
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "created_at_dt": created_at_dt,
            "password_hash": password_hash,
            "generation_credits": generation_credits,
            "subscription_plan_id": subscription_plan_id,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()

        # db.refresh(users_edited_record)

        users_edited_record = (
            users_edited_record.to_dict()
            if hasattr(users_edited_record, "to_dict")
            else vars(users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_edited_record": users_edited_record},
    }
    return res


async def delete_resumes_id(db: Session, id: int):

    query = db.query(models.Resumes)
    query = query.filter(and_(models.Resumes.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        resumes_deleted = record_to_delete.to_dict()
    else:
        resumes_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"resumes_deleted": resumes_deleted},
    }
    return res


async def get_resumes(db: Session):

    query = db.query(models.Resumes)

    resumes_all = query.all()
    resumes_all = (
        [new_data.to_dict() for new_data in resumes_all] if resumes_all else resumes_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"resumes_all": resumes_all},
    }
    return res


async def post_documents(db: Session, raw_data: schemas.PostDocuments):
    user_id: int = raw_data.user_id
    file_url: str = raw_data.file_url
    parsed_text_json: str = raw_data.parsed_text_json
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "user_id": user_id,
        "file_url": file_url,
        "created_at_dt": created_at_dt,
        "parsed_text_json": parsed_text_json,
    }
    new_documents = models.Documents(**record_to_be_added)
    db.add(new_documents)
    db.commit()
    # db.refresh(new_documents)
    documents_inserted_record = new_documents.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"documents_inserted_record": documents_inserted_record},
    }
    return res


async def post_resumes(db: Session, raw_data: schemas.PostResumes):
    user_id: int = raw_data.user_id
    source_document_id: int = raw_data.source_document_id
    title: str = raw_data.title
    generated_content_json: str = raw_data.generated_content_json
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "title": title,
        "user_id": user_id,
        "created_at_dt": created_at_dt,
        "source_document_id": source_document_id,
        "generated_content_json": generated_content_json,
    }
    new_resumes = models.Resumes(**record_to_be_added)
    db.add(new_resumes)
    db.commit()
    # db.refresh(new_resumes)
    resumes_inserted_record = new_resumes.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"resumes_inserted_record": resumes_inserted_record},
    }
    return res


async def put_subscription_plans_id(
    db: Session, raw_data: schemas.PutSubscriptionPlansId
):
    id: int = raw_data.id
    plan_name: str = raw_data.plan_name
    max_credits: int = raw_data.max_credits
    price_usd: float = raw_data.price_usd
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.SubscriptionPlans)
    query = query.filter(and_(models.SubscriptionPlans.id == id))
    subscription_plans_edited_record = query.first()

    if subscription_plans_edited_record:
        for key, value in {
            "id": id,
            "plan_name": plan_name,
            "price_usd": price_usd,
            "max_credits": max_credits,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(subscription_plans_edited_record, key, value)

        db.commit()

        # db.refresh(subscription_plans_edited_record)

        subscription_plans_edited_record = (
            subscription_plans_edited_record.to_dict()
            if hasattr(subscription_plans_edited_record, "to_dict")
            else vars(subscription_plans_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"subscription_plans_edited_record": subscription_plans_edited_record},
    }
    return res
