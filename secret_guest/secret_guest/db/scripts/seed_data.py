import asyncio
import json
import logging
from datetime import date, datetime
from pathlib import Path

import bcrypt
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker, create_async_engine

from secret_guest.db.models import (
    Booking,
    City,
    Country,
    Criterion,
    CriterionAnswer,
    CriterionAnswerPhoto,
    Hotel,
    Promocode,
    Role,
    User,
    UserRole,
    Visit,
)
from secret_guest.server.settings import ServerAppSettings as Settings

BASE_DIR = Path(__file__).resolve().parent.parent / "seeds"


def load_json(name: str):
    with open(BASE_DIR / f"{name}.json", encoding="utf-8") as f:
        return json.load(f)


def hash_password(password: str) -> str:
    salt = bcrypt.gensalt()
    hashed = bcrypt.hashpw(password.encode(), salt)
    return hashed.decode()


async def get_or_create(session: AsyncSession, model, defaults=None, **kwargs):
    stmt = select(model).filter_by(**kwargs)
    result = await session.execute(stmt)
    instance = result.scalar_one_or_none()
    if instance:
        return instance, False
    params = {**kwargs, **(defaults or {})}
    instance = model(**params)
    session.add(instance)
    await session.flush()
    return instance, True


async def seed_roles(session: AsyncSession):
    for role in load_json("roles"):
        _, created = await get_or_create(session, Role, **role)
        if created:
            logging.info("Created role: %s", role["name"])


async def seed_users(session: AsyncSession):
    for u in load_json("users"):
        user, created = await get_or_create(
            session,
            User,
            email=u["email"],
            defaults=dict(
                password_hash=hash_password(u["password"]),
                first_name=u["first_name"],
                last_name=u["last_name"],
                phone=u["phone"],
                dob=date.fromisoformat(u["dob"]),
                # Django-compatible fields
                username=u["username"],
                is_superuser=u["is_superuser"],
                is_staff=u["is_staff"],
                is_active=u["is_active"],
                date_joined=datetime.fromisoformat(
                    u["date_joined"].replace("Z", "+00:00")
                ),
            ),
        )
        if created:
            logging.info("Created user: %s", u["email"])

        role_stmt = select(Role).where(Role.name == u["role"])
        role = (await session.execute(role_stmt)).scalar_one()
        _, rel_created = await get_or_create(
            session,
            UserRole,
            user_id=user.id,
            role_id=role.id,
        )
        if rel_created:
            logging.info("Assigned role %s to %s", role.name, user.email)


async def seed_countries(session: AsyncSession):
    for c in load_json("countries"):
        _, created = await get_or_create(
            session,
            Country,
            code=c["code"],
            defaults={"name": c["name"]},
        )
        if created:
            logging.info("Created country %s", c["name"])


async def seed_cities(session: AsyncSession):
    for city in load_json("cities"):
        country_stmt = select(Country).where(Country.code == city["country_code"])
        country = (await session.execute(country_stmt)).scalar_one()

        _, created = await get_or_create(
            session,
            City,
            name=city["name"],
            country_id=country.id,
        )
        if created:
            logging.info("Created city %s (%s)", city["name"], country.name)


async def seed_hotels(session: AsyncSession):
    for h in load_json("hotels"):
        country_stmt = select(Country).where(Country.code == h["country_code"])
        country = (await session.execute(country_stmt)).scalar_one()

        city_stmt = select(City).where(
            City.name == h["city_name"],
            City.country_id == country.id,
        )
        city = (await session.execute(city_stmt)).scalar_one()

        await get_or_create(
            session,
            Hotel,
            name=h["name"],
            defaults=dict(rating=h["rating"], url=h["url"], city_id=city.id),
        )


async def seed_criteria(session: AsyncSession):
    for c in load_json("criteria"):
        _, created = await get_or_create(session, Criterion, name=c["name"], defaults=c)
        if created:
            logging.info("Created criteria: %s", c["name"])


async def seed_promocodes(session: AsyncSession):
    for p in load_json("promocodes"):
        p["expiration_date"] = date.fromisoformat(p["expiration_date"])
        _, created = await get_or_create(session, Promocode, code=p["code"], defaults=p)
        if created:
            logging.info("Created promocode: %s", p["code"])


async def seed_bookings(session: AsyncSession):
    for b in load_json("bookings"):
        user_stmt = select(User).where(User.email == b["user_email"])
        user = (await session.execute(user_stmt)).scalar_one()

        hotel_stmt = select(Hotel).where(Hotel.name == b["hotel_name"])
        hotel = (await session.execute(hotel_stmt)).scalar_one()

        _, created = await get_or_create(
            session,
            Booking,
            code=b["code"],
            defaults=dict(
                user_id=user.id,
                hotel_id=hotel.id,
                since=date.fromisoformat(b["since"]),
                until=date.fromisoformat(b["until"]),
            ),
        )
        if created:
            logging.info("Created booking: %s", b["code"])


async def seed_visits(session: AsyncSession):
    visits_data = load_json("visits")

    for v in visits_data:
        booking_stmt = select(Booking).where(Booking.code == v["booking_code"])
        booking = (await session.execute(booking_stmt)).scalar_one()

        visit, created = await get_or_create(
            session,
            Visit,
            booking_id=booking.id,
            defaults=dict(status=v["status"]),
        )
        if created:
            logging.info("Created visit for booking %s", v["booking_code"])
        else:
            if visit.status != v["status"]:
                visit.status = v["status"]
                logging.info("Updated visit %s status to %s", visit.id, v["status"])


async def seed_criteria_answers(session: AsyncSession):
    for r in load_json("criteria_answers"):
        booking_stmt = select(Booking).where(Booking.code == r["booking_code"])
        booking = (await session.execute(booking_stmt)).scalar_one()

        visit, visit_created = await get_or_create(
            session,
            Visit,
            booking_id=booking.id,
            defaults=dict(status="completed"),
        )
        if visit_created:
            logging.info("Created visit for booking %s", r["booking_code"])

        criterion_stmt = select(Criterion).where(Criterion.name == r["criterion_name"])
        criterion = (await session.execute(criterion_stmt)).scalar_one()

        criterion_answer, criterion_answer_created = await get_or_create(
            session,
            CriterionAnswer,
            visit_id=visit.id,
            criterion_id=criterion.id,
            defaults=dict(
                rate=r["rate"],
                comment=r["comment"],
            ),
        )
        if criterion_answer_created:
            logging.info(
                "Created criterion_answer for visit %s (booking=%s, criterion=%s)",
                visit.id,
                r["booking_code"],
                r["criterion_name"],
            )

        for photo in r.get("photos", []):
            _, ph_created = await get_or_create(
                session,
                CriterionAnswerPhoto,
                criterion_answer_id=criterion_answer.id,
                s3_url=photo["s3_url"],
            )
            if ph_created:
                logging.info(
                    "Added photo %s for criterion_answer %s",
                    photo["s3_url"],
                    criterion_answer.id,
                )


async def main():
    settings = Settings()
    logging.basicConfig(level=settings.logging.level, format=settings.logging.format)

    engine = create_async_engine(settings.database.url)
    SessionLocal = async_sessionmaker(
        engine,
        class_=AsyncSession,
        expire_on_commit=False,
    )

    async with SessionLocal() as session:
        await seed_roles(session)
        await seed_users(session)
        await seed_countries(session)
        await seed_cities(session)
        await seed_hotels(session)
        await seed_criteria(session)
        await seed_promocodes(session)
        await seed_bookings(session)
        await seed_visits(session)
        await seed_criteria_answers(session)
        await session.commit()


if __name__ == "__main__":
    asyncio.run(main())
