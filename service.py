from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


async def post_contact_submissions(
    db: Session, raw_data: schemas.PostContactSubmissions
):
    name: str = raw_data.name
    email: str = raw_data.email
    subject: str = raw_data.subject
    message: str = raw_data.message
    submitted_at: datetime.datetime = raw_data.submitted_at

    record_to_be_added = {
        "name": name,
        "email": email,
        "message": message,
        "subject": subject,
        "submitted_at": submitted_at,
    }
    new_contact_submissions = models.ContactSubmissions(**record_to_be_added)
    db.add(new_contact_submissions)
    db.commit()
    db.refresh(new_contact_submissions)
    contact_submissions_inserted_record = new_contact_submissions.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "contact_submissions_inserted_record": contact_submissions_inserted_record
        },
    }
    return res
